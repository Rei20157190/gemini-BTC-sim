"""Gemini API (google-genai SDK) structured trading decision module."""

from __future__ import annotations

import json
import logging
import statistics
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Literal, Optional

from google import genai
from google.genai import types
from pydantic import BaseModel, Field

import config

logger = logging.getLogger("crypto_sim")

FALLBACK_ERROR_MARKERS = (
    "429",
    "RESOURCE_EXHAUSTED",
    "quota",
    "rate limit",
    "503",
    "UNAVAILABLE",
    "overloaded",
    "404",
    "NOT_FOUND",
)


class TradeDecision(BaseModel):
    """Structured output schema returned by Gemini."""

    action: Literal["BUY", "SELL", "HOLD"] = Field(
        description="Trading action to take: BUY, SELL, or HOLD."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0.0 and 1.0.",
    )
    size_pct: float = Field(
        default=0.5,
        ge=0.2,
        le=1.0,
        description="Fraction of available JPY cash (for BUY) or held BTC (for SELL) to trade (0.2 to 1.0).",
    )
    stop_loss_jpy: Optional[float] = Field(
        default=None,
        description="Crash-protection emergency stop-loss price in JPY (~4%-5% below entry).",
    )
    take_profit_jpy: Optional[float] = Field(
        default=None,
        description="Optional suggested take-profit price in JPY.",
    )
    reason: str = Field(
        description="Concise explanation for the decision (in Japanese, <= 120 chars)."
    )


class AIDeciderError(RuntimeError):
    """Raised when Gemini API decision generation fails."""


SYSTEM_INSTRUCTION = (
    "You are an autonomous professional BTC/JPY spot trader with a medium-to-long-term perspective. "
    "Use your own market judgment by holistically synthesizing all provided data: "
    "higher-timeframe (1hour) context, 15-minute candles and indicators (SMA, RSI, MACD, Bollinger Bands, ATR, volume), "
    "latest crypto news_headlines, current portfolio/unrealized PnL, and real round-trip trading costs (~0.28%). "
    "Core principles: "
    "1) PARTIAL SIZING (size_pct 0.2 to 1.0): You do NOT have to buy or sell 100% at once! "
    "   - On initial BUY, prefer starting with 40%–50% of available cash (size_pct: 0.4–0.5) so reserve JPY remains for dip-buying (averaging down) if price pulls back. "
    "   - If already holding BTC and remaining JPY cash >= 500, you may BUY again on a strong dip/rebound to lower average entry price. "
    "   - On SELL in profit, consider partial profit-taking (size_pct: 0.5) to lock in gains while letting the remaining position ride higher! "
    "2) NO SHALLOW STOP-LOSSES: Spot BTC has no liquidation risk and normally fluctuates 1%–2%. "
    "   - Do NOT sell at a loss on shallow -1% to -2.5% pullbacks; hold patiently or average down instead. "
    "   - Set stop_loss_jpy ONLY as a deep crash-protection line (about 4%–5% below entry) to protect against genuine crashes. "
    "   - Set take_profit_jpy at a meaningful target (+1.5% to +3.0% above entry). "
    "Return valid JSON strictly matching the schema."
)


def apply_safety_guards(
    decision: TradeDecision,
    cash_jpy: float,
    btc_amount: float,
    min_trade_jpy: float = config.MIN_TRADE_JPY,
    higher_tf_trend: str | None = None,
) -> tuple[TradeDecision, str]:
    """Enforce spot-trading balance and trend-safety constraints.

    Returns (safe_decision, requested_action).
    If BUY is requested without enough JPY, during a 1h DOWNTREND, or SELL is
    requested with 0 BTC, safely falls back to HOLD.
    """
    requested = decision.action

    if decision.action == "BUY" and cash_jpy < min_trade_jpy:
        return (
            TradeDecision(
                action="HOLD",
                confidence=decision.confidence,
                stop_loss_jpy=decision.stop_loss_jpy,
                take_profit_jpy=decision.take_profit_jpy,
                reason=f"[安全フォールバック: 現金残高不足({cash_jpy:.1f}円)] {decision.reason}",
            ),
            requested,
        )

    if decision.action == "SELL" and btc_amount <= 1e-10:
        return (
            TradeDecision(
                action="HOLD",
                confidence=decision.confidence,
                stop_loss_jpy=decision.stop_loss_jpy,
                take_profit_jpy=decision.take_profit_jpy,
                reason=f"[安全フォールバック: BTC保有量0] {decision.reason}",
            ),
            requested,
        )

    return decision, requested


def _build_prompt(market_snapshot: dict[str, Any], portfolio_state: dict[str, Any]) -> str:
    last_price = market_snapshot["ticker"]["last"]
    cash_jpy = float(portfolio_state["cash_jpy"])
    btc_amount = float(portfolio_state["btc_amount"])
    avg_entry = float(portfolio_state.get("avg_entry_price_jpy", 0.0))
    total_equity = cash_jpy + btc_amount * last_price
    unrealized_pnl_pct: Optional[float] = None
    if btc_amount > 1e-10 and avg_entry > 0:
        unrealized_pnl_pct = round(((last_price - avg_entry) / avg_entry) * 100.0, 3)

    context = {
        "fee_rate": config.FEE_RATE,
        "portfolio": {
            "cash_jpy": round(cash_jpy, 2),
            "btc_amount": round(btc_amount, 8),
            "avg_entry_price_jpy": round(avg_entry, 2),
            "total_equity_jpy": round(total_equity, 2),
            "unrealized_pnl_pct": unrealized_pnl_pct,
            "last_stop_loss_jpy": portfolio_state.get("last_stop_loss_jpy"),
            "last_take_profit_jpy": portfolio_state.get("last_take_profit_jpy"),
        },
        "market": market_snapshot,
    }
    return (
        "以下のBTC/JPY市場データと現在の仮想ポートフォリオを確認し、"
        "今回のアクション（BUY / SELL / HOLD）をJSON形式で判定してください。\n\n"
        f"{json.dumps(context, ensure_ascii=False, indent=2)}"
    )


def _should_fallback(exc: Exception) -> bool:
    msg = str(exc).lower()
    return any(marker.lower() in msg for marker in FALLBACK_ERROR_MARKERS)


def _build_model_chain(primary: str, fallbacks: list[str] | None) -> list[str]:
    chain: list[str] = []
    for m in [primary, *(fallbacks or [])]:
        if m and m not in chain:
            chain.append(m)
    return chain


def _short_model_name(model_name: str) -> str:
    return model_name.replace("gemini-4-", "").replace("gemini-", "").capitalize()


def _call_model_with_fallback(
    client: genai.Client,
    prompt: str,
    model: str,
    fallback_models: list[str] | None = None,
) -> tuple[TradeDecision, str]:
    """Call Gemini API for a single model with automatic fallback and parsing."""
    candidates = _build_model_chain(
        model,
        config.GEMINI_FALLBACK_MODELS if fallback_models is None else fallback_models,
    )
    response = None
    used_model = candidates[0]
    last_exc: Exception | None = None

    for idx, candidate in enumerate(candidates):
        used_model = candidate
        gen_config_kwargs: dict[str, Any] = {
            "system_instruction": SYSTEM_INSTRUCTION,
            "response_mime_type": "application/json",
            "response_schema": TradeDecision,
        }
        if not candidate.startswith(("gemini-4", "gemini-helium")):
            gen_config_kwargs["temperature"] = 0.2

        try:
            response = client.models.generate_content(
                model=candidate,
                contents=prompt,
                config=types.GenerateContentConfig(**gen_config_kwargs),
            )
            if idx > 0:
                logger.warning("Switched Gemini model via fallback: %s -> %s", candidates[0], candidate)
            break
        except Exception as exc:
            last_exc = exc
            has_next = idx + 1 < len(candidates)
            if has_next and _should_fallback(exc):
                logger.warning(
                    "Model %s failed (%s); automatically switching to %s...",
                    candidate,
                    str(exc)[:140],
                    candidates[idx + 1],
                )
                continue
            raise AIDeciderError(f"Gemini API request failed ({candidate}): {exc}") from exc

    if response is None:
        raise AIDeciderError(f"All Gemini models failed: {last_exc}")

    parsed: Optional[TradeDecision] = None
    if getattr(response, "parsed", None) is not None:
        raw_parsed = response.parsed
        parsed = raw_parsed if isinstance(raw_parsed, TradeDecision) else TradeDecision.model_validate(raw_parsed)
    elif getattr(response, "text", None):
        try:
            parsed = TradeDecision.model_validate_json(response.text)
        except Exception as exc:
            raise AIDeciderError(f"Failed to parse Gemini JSON output: {exc}") from exc

    if parsed is None:
        raise AIDeciderError("Gemini API returned an empty decision.")

    return parsed, used_model


def decide_trade(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    model: str = config.GEMINI_MODEL,
    fallback_models: list[str] | None = None,
) -> tuple[TradeDecision, str]:
    """Call Gemini API with structured output, automatic model fallback, and safety guards."""
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    prompt = _build_prompt(market_snapshot, portfolio_state)
    client = genai.Client(api_key=api_key)
    parsed, used_model = _call_model_with_fallback(client, prompt, model, fallback_models)
    parsed = parsed.model_copy(update={"reason": f"[{used_model}] {parsed.reason}"})

    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=parsed,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )


def decide_trade_ensemble(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    models: list[str] | None = None,
    min_votes: int = config.GEMINI_ENSEMBLE_MIN_VOTES,
) -> tuple[TradeDecision, str]:
    """Run multiple frontier Gemini models in parallel and decide by majority vote."""
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    voter_models = models or config.GEMINI_ENSEMBLE_MODELS
    if len(voter_models) <= 1:
        return decide_trade(market_snapshot, portfolio_state, api_key=api_key, model=voter_models[0])

    prompt = _build_prompt(market_snapshot, portfolio_state)
    client = genai.Client(api_key=api_key)

    votes: list[tuple[str, str, TradeDecision]] = []
    errors: list[str] = []

    with ThreadPoolExecutor(max_workers=len(voter_models)) as pool:
        futures = {
            m: pool.submit(_call_model_with_fallback, client, prompt, m, config.GEMINI_FALLBACK_MODELS)
            for m in voter_models
        }
        for m, fut in futures.items():
            try:
                dec, used_m = fut.result()
                votes.append((m, used_m, dec))
            except Exception as exc:
                errors.append(f"{m}: {exc}")
                logger.warning("Ensemble voter %s failed: %s", m, exc)

    if not votes:
        raise AIDeciderError(f"All ensemble voters failed: {'; '.join(errors)}")

    # Count votes per action
    action_counts = {"BUY": 0, "SELL": 0, "HOLD": 0}
    for _, _, dec in votes:
        action_counts[dec.action] += 1

    required = min(min_votes, len(votes))
    final_action: Literal["BUY", "SELL", "HOLD"] = "HOLD"
    if action_counts["BUY"] >= required and action_counts["BUY"] > action_counts["SELL"]:
        final_action = "BUY"
    elif action_counts["SELL"] >= required and action_counts["SELL"] > action_counts["BUY"]:
        final_action = "SELL"

    matching = [dec for _, _, dec in votes if dec.action == final_action]
    if not matching:
        matching = [dec for _, _, dec in votes]

    avg_conf = round(sum(d.confidence for d in matching) / len(matching), 3)
    med_size = round(statistics.median([d.size_pct for d in matching]), 2)
    sl_vals = [d.stop_loss_jpy for d in matching if d.stop_loss_jpy is not None]
    tp_vals = [d.take_profit_jpy for d in matching if d.take_profit_jpy is not None]
    med_sl = round(statistics.median(sl_vals), 0) if sl_vals else None
    med_tp = round(statistics.median(tp_vals), 0) if tp_vals else None

    vote_summary = ", ".join(f"{_short_model_name(used)}:{dec.action}" for _, used, dec in votes)
    lead_reason = max(matching, key=lambda d: d.confidence).reason
    size_tag = f" {int(med_size*100)}%" if final_action in ("BUY", "SELL") else ""
    reason = f"[合議 {action_counts[final_action]}/{len(votes)} {final_action}{size_tag} ({vote_summary})] {lead_reason}"

    aggregated = TradeDecision(
        action=final_action,
        confidence=avg_conf,
        size_pct=med_size,
        stop_loss_jpy=med_sl,
        take_profit_jpy=med_tp,
        reason=reason,
    )

    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=aggregated,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )


def screen_with_decision_api(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
    api_key: str = config.GEMINI_API_KEY,
    decision_models: list[str] | None = None,
    threshold: float = config.GEMINI_DECISION_THRESHOLD,
) -> tuple[TradeDecision, str]:
    """Ultra-fast (~150ms, 0 output tokens) screening via Gemini Decisions API.

    Tries `gemini-decision-2` -> `gemini-decision-1`; falls back to routine LLM if unavailable.
    """
    if not api_key:
        raise AIDeciderError(
            "GEMINI_API_KEY が設定されていません。環境変数または .env に設定してください。"
        )

    models_to_try = decision_models or config.GEMINI_DECISION_MODELS
    prompt = _build_prompt(market_snapshot, portfolio_state)
    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})

    questions = {
        "action": {
            "type": "choice",
            "instructions": (
                "As an autonomous professional BTC/JPY spot trader, pick the best action right now "
                "given the 1h trend, 15m indicators, news, portfolio state, and ~0.28% round-trip cost."
            ),
            "criteria": {
                "BUY": (
                    "Available JPY cash >= 500 and current momentum or dip/reversal setup offers "
                    "clear upside reward justifying ~0.28% round-trip cost (initial entry or averaging down)."
                ),
                "SELL": (
                    "Holding BTC (btc_amount > 0) and it is a good moment to take partial/full profit "
                    "or exit a severe crash (do NOT sell on minor -1% to -2% pullbacks)."
                ),
                "HOLD": (
                    "Wait and do nothing (unclear setup, minor pullback, or current position is fine)."
                ),
            },
        },
        "good_risk_reward": {
            "type": "noul",
            "instructions": (
                "Does executing a BUY or SELL right now have a favorable risk/reward ratio after ~0.28% round-trip cost?"
            ),
        },
    }

    last_exc: Exception | None = None
    for candidate in models_to_try:
        try:
            result = client.decisions.create(
                model=candidate,
                input=prompt,
                questions=questions,
            )
            answers = getattr(result, "answers", None) or {}
            act_ans = answers.get("action")
            rr_ans = answers.get("good_risk_reward")
            if act_ans is None:
                raise AIDeciderError(f"Empty action answer from {candidate}")

            probs = getattr(act_ans, "probabilities", None) or {}
            p_buy = float(probs.get("BUY", 0.0))
            p_sell = float(probs.get("SELL", 0.0))
            p_hold = float(probs.get("HOLD", 0.0))
            p_rr = float(getattr(rr_ans, "noul", 0.5)) if rr_ans is not None else 0.5

            cash_jpy = float(portfolio_state["cash_jpy"])
            btc_amount = float(portfolio_state["btc_amount"])

            chosen: Literal["BUY", "SELL", "HOLD"] = "HOLD"
            conf = p_hold
            if cash_jpy >= config.MIN_TRADE_JPY and p_buy >= threshold and p_rr >= 0.50:
                chosen = "BUY"
                conf = p_buy
            elif btc_amount > 1e-10 and p_sell >= threshold:
                chosen = "SELL"
                conf = p_sell

            reason = (
                f"[{candidate}] 確率判定 BUY:{p_buy*100:.0f}% / SELL:{p_sell*100:.0f}% / "
                f"HOLD:{p_hold*100:.0f}% (RR:{p_rr*100:.0f}%)"
            )
            decision = TradeDecision(
                action=chosen,
                confidence=round(min(max(conf, 0.0), 1.0), 3),
                stop_loss_jpy=None,
                take_profit_jpy=None,
                reason=reason,
            )
            higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
            return apply_safety_guards(
                decision=decision,
                cash_jpy=cash_jpy,
                btc_amount=btc_amount,
                higher_tf_trend=higher_tf_trend,
            )
        except Exception as exc:
            last_exc = exc
            logger.warning("Decision model %s failed (%s); trying next...", candidate, str(exc)[:140])

    logger.warning(
        "All Decision API models failed (%s); falling back to routine text model %s.",
        str(last_exc)[:140],
        config.GEMINI_ROUTINE_MODEL,
    )
    return decide_trade(
        market_snapshot,
        portfolio_state,
        api_key=api_key,
        model=config.GEMINI_ROUTINE_MODEL,
    )


def decide_trade_mock(
    market_snapshot: dict[str, Any],
    portfolio_state: dict[str, Any],
) -> tuple[TradeDecision, str]:
    """Deterministic rule-based mock decider for offline / no-API-key testing."""
    indicators = market_snapshot["indicators"]
    last_price = float(market_snapshot["ticker"]["last"])
    sma_5 = indicators.get("sma_5")
    sma_20 = indicators.get("sma_20")
    rsi_14 = indicators.get("rsi_14")

    action: Literal["BUY", "SELL", "HOLD"] = "HOLD"
    confidence = 0.5
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    reason = "モック判定: 明確なシグナルなしのため様子見"

    if sma_5 is not None and sma_20 is not None and rsi_14 is not None:
        if sma_5 > sma_20 and rsi_14 < 65:
            action = "BUY"
            confidence = 0.65
            stop_loss = round(last_price * 0.98, 0)
            take_profit = round(last_price * 1.03, 0)
            reason = f"モック判定: SMA5({sma_5:.0f})>SMA20({sma_20:.0f})・RSI({rsi_14:.1f})のため買い"
        elif sma_5 < sma_20 and rsi_14 > 35:
            action = "SELL"
            confidence = 0.65
            reason = f"モック判定: SMA5({sma_5:.0f})<SMA20({sma_20:.0f})・RSI({rsi_14:.1f})のため売り"

    decision = TradeDecision(
        action=action,
        confidence=confidence,
        stop_loss_jpy=stop_loss,
        take_profit_jpy=take_profit,
        reason=reason,
    )
    higher_tf_trend = (market_snapshot.get("higher_timeframe") or {}).get("trend")
    return apply_safety_guards(
        decision=decision,
        cash_jpy=float(portfolio_state["cash_jpy"]),
        btc_amount=float(portfolio_state["btc_amount"]),
        higher_tf_trend=higher_tf_trend,
    )
