# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 22:15:14 JST` / 状態更新: `2026-12-15 22:13:24 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,987.16 円** |
| **損益（初期 50,000 円比）** | 📉 **-12.84 円（-0.03%）** |
| **最新 BTC/JPY 価格** | 7,434,906 円 |
| **現金残高（JPY）** | 49,987.16 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 3 / 3 / 766（監視ログ 29921 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 22:13 | ⚪ HOLD | 7,430,289 | 0.00 | 49,987.16 | 0.60 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] RSIが72以上と買われ過ぎ水準にあり、ボリンジャーバンド上限近辺のため、新規買いは見送り様子見。 |
| 12/15 22:06 | ⚪ HOLD | 7,445,135 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが74.79と買われすぎ圏にあり、ボリンジャーバンド上限近辺のため、新規買いは様子見します。 |
| 12/15 22:01 | ⚪ HOLD | 7,438,995 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが74超と買われ過ぎ領域にあり、ボリンジャーバンドの上限に近づいているため、新規買いは様子見します。 |
| 12/15 21:56 | ⚪ HOLD | 7,442,420 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが買われすぎ水準(74.48)かつ上位足はダウントレンド中のため、新規買いは見送り様子見。 |
| 12/15 21:51 | ⚪ HOLD | 7,429,690 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] 15分足RSIが72以上と買われ過ぎ領域にあり、ボリンジャーバンドの上限近辺。新規買いは見送り様子見。 |
| 12/15 21:45 | ⚪ HOLD | 7,434,151 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] 15分足でRSIが73超と買われ過ぎ領域にあり、ボリンジャーバンド上限付近のため追随買いは見送り様子見。 |
| 12/15 21:42 | ⚪ HOLD | 7,409,903 | 0.00 | 49,987.16 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash:HOLD, 3.5-flash-lite:HOLD)] 15分足でRSIが71.3と過熱感があり、747万円からの強力な上髭を形成。1時間足も下降トレンド傾向のため静観。 |
| 12/15 21:35 | 🔴 SELL | 7,436,712 | 60.06 | 49,987.16 | 0.85 | [合議 2/2 SELL (3.5-flash-lite:SELL, 3.6-flash:SELL)] ボリンジャーバンド上限に達しRSIも75超過と過熱感があるため、利益を確定します。 |
| 12/15 21:34 | ⚪ HOLD | 7,420,000 | 0.00 | 49,934.74 | 0.72 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash:HOLD)] 平均取得単価を回復し強気モメンタム（15分足RSI 72.37）が継続中。目標利確ライン（745万円）に向けて保有を継続。 |
| 12/15 21:31 | ⚪ HOLD | 7,391,194 | 0.00 | 49,694.82 | 0.65 | [gemini-3.5-flash-lite] 15分足でRSIが買われすぎ圏に近づくもMACD好転は継続中。ボリンジャーバンド上村付近で様子見。 |
| 12/15 21:26 | ⚪ HOLD | 7,370,477 | 0.00 | 49,599.25 | 0.65 | [gemini-3.5-flash-lite] MACDは強気、ボリンジャーバンド上部付近で推移。上位足はダウントレンドだが足元反発の動きを継続中で保有継続。 |
| 12/15 21:20 | ⚪ HOLD | 7,372,007 | 0.00 | 49,589.40 | 0.65 | [gemini-3.5-flash-lite] ボリンジャー上限手前で推移しMACDも強いが、上位足のトレンドが下向きのためポジションを維持して様子見する。 |
| 12/15 21:15 | ⚪ HOLD | 7,378,475 | 0.00 | 49,641.40 | 0.70 | [gemini-3.5-flash-lite] 15分足はボリンジャー上限に近くRSIも強気ですが上位足が下落トレンドのため、現状は利食い・損切り水準を維持してホールドします。 |
| 12/15 21:11 | ⚪ HOLD | 7,379,022 | 0.00 | 49,658.97 | 0.60 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限近辺かつRSIが67を超えやや買われすぎだが、MACDは強気。上位足は下降トレンドのため利食いに備えつつHOLD。 |
| 12/15 21:06 | ⚪ HOLD | 7,366,437 | 0.00 | 49,580.28 | 0.65 | [gemini-3.5-flash-lite] MACDは強気だが上位足はダウントレンド。ボリンジャー上限付近で推移しており様子見。ポジション保持。 |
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
