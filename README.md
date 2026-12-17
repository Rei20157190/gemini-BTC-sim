# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 20:45:05 JST` / 状態更新: `2026-12-17 20:42:26 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,899.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,100.75 円（-2.20%）** |
| **最新 BTC/JPY 価格** | 7,403,280 円 |
| **現金残高（JPY）** | 48,899.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 7 / 7 / 1341（監視ログ 44499 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 20:42 | ⚪ HOLD | 7,407,229 | 0.00 | 48,899.25 | 0.65 | [合議 2/2 HOLD (3.5-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇トレンドだが、15分足で750万円からの上ヒゲとRSI70超の過熱感があり押し目待ち。 |
| 12/17 20:39 | ⚪ HOLD | 7,500,000 | 0.00 | 48,899.25 | 0.58 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 15分足RSIが70付近でボリンジャーバンド上限に達しており、直近足の上影線から短期的過熱感が見られるため押し目を待機。 |
| 12/17 20:34 | ⚪ HOLD | 7,400,001 | 0.00 | 48,899.25 | 0.62 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇トレンドで好材料もあるが、15分足BB94%・RSI68.5と過熱感があり741.6万円付近で上値が重いため、押し目を待って見送り。 |
| 12/17 20:29 | ⚪ HOLD | 7,405,222 | 0.00 | 48,899.25 | 0.68 | [gemini-3.6-flash] 1時間足・15分足ともに強い上昇トレンドですが、15分足RSIが70を超えBB上限を上回る過熱状態です。短期的な調整・押し目を待つため静観します。 |
| 12/17 20:22 | ⚪ HOLD | 7,416,709 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] RSIが71.7と買われすぎ圏にあり、ボリンジャーバンドの上限を超過しているため、押し目を待つのが賢明。 |
| 12/17 20:16 | ⚪ HOLD | 7,401,510 | 0.00 | 48,899.25 | 0.65 | [gemini-3.6-flash] 上位足は上昇トレンドですが、15分足のBB上限越え（102.7%）・RSI70超え・出来高急減が見られるため高値掴みを避け押し目を待つ。 |
| 12/17 20:10 | ⚪ HOLD | 7,394,519 | 0.00 | 48,899.25 | 0.66 | [合議 2/3 HOLD (Hydrogen:HOLD, 3.5-flash:BUY, 3.5-flash-lite:HOLD)] 1時間足は上昇トレンドで好材料もあるが、15分足BB上限突破(110%)・RSI69と短期的に過熱感。直近高値付近での高値掴みを避け、押し目待ちでHOLD。 |
| 12/17 20:01 | ⚪ HOLD | 7,377,588 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限に達し、RSIも買われすぎ圏に近づいているため新規買いは見送り様子見。 |
| 12/17 19:58 | ⚪ HOLD | 7,358,999 | 0.00 | 48,899.25 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺で加熱感があり、短期的押し目を待ちます。 |
| 12/17 19:53 | ⚪ HOLD | 7,357,152 | 0.00 | 48,899.25 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだがボリンジャーバンドの上限付近に位置しており、短期的調整リスクを考慮し一旦様子見する。 |
| 12/17 19:48 | ⚪ HOLD | 7,349,999 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが現在価格はボリンジャー上限付近でやや加熱気味のため、新規買いは見送り様子見。 |
| 12/17 19:26 | ⚪ HOLD | 7,320,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、MACDヒストグラムがマイナス圏でモメンタムが弱く、様子見が賢明。 |
| 12/17 19:21 | ⚪ HOLD | 7,326,565 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期のMACDヒストグラムがマイナス圏で推移しており、様子見します。 |
| 12/17 19:15 | ⚪ HOLD | 7,312,708 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだがMACDヒストグラムが縮小中で明確なエントリーシグナルを待つ。 |
| 12/17 19:14 | ⚪ HOLD | 7,310,228 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、MACDヒストグラムが弱含んでおり、様子見とする。 |
<!-- DASHBOARD:END -->

bitbank公開API（`https://public.bitbank.cc`）から BTC/JPY の相場データを取得し、Gemini API（`google-genai` SDK）の構造化出力で売買判定を行って、仮想残高 10,000円から24時間シミュレーションを回すPythonスクリプト群です。

## ファイル構成

- `config.py`: 初期資金（10,000円）、ループ間隔（デフォルト900秒）、仮想手数料率（0.1%）、環境変数 `GEMINI_API_KEY` の読み込み
- `market_data.py`: bitbank公開APIの `/{pair}/ticker` および `/{pair}/candlestick/{candle-type}/{YYYYMMDD}` を取得し、SMA5 / SMA20 / RSI14 を計算
- `ai_decider.py`: `google-genai` SDK + Pydantic で `BUY` / `SELL` / `HOLD` を構造化出力。残高不足やBTC保有量0での不正アクションは自動で `HOLD` にフォールバック
- `simulator.py`: `state.json` と `trades.csv` を更新しながら例外処理付きで24時間ループ実行
- `state.json`: 現在の仮想残高・BTC保有量・平均取得単価（自動生成）
- `trades.csv`: 売買履歴と評価額推移ログ（自動生成）

## セットアップ

```powershell
cd C:\Users\rei23\.gemini\antigravity\scratch\crypto_sim
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`.env.example` を `.env` にコピーし、`GEMINI_API_KEY` を設定してください（または環境変数 `$env:GEMINI_API_KEY` を設定）。

## 実行方法

### 1. 単発テスト（`--once`）

```powershell
# Gemini API を使った本番形式の単発テスト（GEMINI_API_KEY が必要）
.\.venv\Scripts\python.exe simulator.py --once

# APIキーなしで bitbank取得〜仮想約定〜ファイル保存の流れを確認する場合
.\.venv\Scripts\python.exe simulator.py --once --mock-ai
```

### 2. 24時間連続シミュレーション（ローカル実行）

```powershell
# デフォルト（15分間隔 / 24時間）
.\.venv\Scripts\python.exe simulator.py

# 例: 10分間隔（600秒）で24時間実行
.\.venv\Scripts\python.exe simulator.py --interval 600 --duration-hours 24
```

### 3. GitHub Actions でクラウド自動実行（PC電源OFFで稼働）

1. GitHub で **Private リポジトリ**を作成する。
2. リポジトリの `Settings > Secrets and variables > Actions > New repository secret` で、名前 `GEMINI_API_KEY` に API キーを登録する。
3. このフォルダを GitHub に push する（`.env` は `.gitignore` で除外されます）。
4. GitHub の `Actions` タブから `BTC/JPY Paper Trading Simulator` を選び、`Run workflow` で初回テストを実行。以降は15分おきに自動実行され、`state.json` と `trades.csv` が自動でコミットされます。
