# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 13:15:02 JST` / 状態更新: `2026-12-17 13:11:37 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,040.64 円** |
| **損益（初期 50,000 円比）** | 📉 **-959.36 円（-1.92%）** |
| **最新 BTC/JPY 価格** | 7,286,916 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672695 BTC |
| **平均取得単価** | 7,323,867 円 |
| **損切り / 利確ライン** | 7,215,000 円 / 7,440,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 7 / 6 / 1258（監視ログ 42238 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 13:11 | ⚪ HOLD | 7,302,150 | 0.00 | 49,106.74 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、ボリンジャーバンドやRSIも安定。現ポジションをホールドして様子見。 |
| 12/17 13:06 | ⚪ HOLD | 7,317,587 | 0.00 | 49,225.04 | 0.75 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中で、MACD・RSIも強気を示唆しています。ボリンジャーバンドの上限付近のため保有継続。 |
| 12/17 13:01 | ⚪ HOLD | 7,313,489 | 0.00 | 49,188.94 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持し、MACDやRSIも強気を示唆。ボリンジャーバンド上限に接近しつつホールドを継続。 |
| 12/17 12:56 | ⚪ HOLD | 7,309,334 | 0.00 | 49,191.86 | 0.75 | [gemini-3.5-flash-lite] 上位足は上昇トレンド継続中。ボリンジャーバンド上部付近での値動きを注視し、ポジションを保持。 |
| 12/17 12:51 | ⚪ HOLD | 7,302,783 | 0.00 | 49,125.45 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でRSIも許容範囲。小幅な含み損だがホールドして様子を見る。 |
| 12/17 12:45 | ⚪ HOLD | 7,315,753 | 0.00 | 49,221.09 | 0.75 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でMACDも好転、直近急騰後のレンジ推移のためポジションを維持する。 |
| 12/17 12:41 | 🟢 BUY | 7,315,079 | 59.12 | 49,198.32 | 0.69 | [合議 2/3 BUY (3.5-flash-lite:BUY, 3.5-flash-lite:BUY, 3.5-flash-lite:HOLD)] 1時間足の上昇トレンド継続と直近の強い買い気配（出来高増・陽線）を評価。押し目からのブレイクを狙う。 |
| 12/17 12:41 | ⚪ HOLD | 7,346,130 | 0.00 | 49,267.26 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇トレンドも、15分足でボリンジャーバンド上限到達かつRSI70超と短期過熱感。押し目形成待ちのため静観。 |
| 12/17 12:40 | ⚪ HOLD | 7,311,558 | 0.00 | 49,267.26 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は上昇トレンドですがボリンジャーバンドの上限近傍かつRSIがやや高いため、新規買いは見送り様子見。 |
| 12/17 12:40 | ⚪ HOLD | 7,342,688 | 0.00 | 49,267.26 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが70に近くボリンジャーバンドの上限に達しているため、高値警戒感から新規買いは見送り様子見。 |
| 12/17 12:40 | ⚪ HOLD | 7,310,498 | 0.00 | 49,267.26 | 0.53 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は上昇トレンドですが、短期的にはボリンジャーバンドの上限に近く慎重姿勢をとります。 |
| 12/17 12:36 | ⚪ HOLD | 7,279,999 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的な方向感が定まらずボラティリティもあるため様子見。 |
| 12/17 12:30 | ⚪ HOLD | 7,276,261 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが短期的には横ばい推移。MACDヒストグラムが弱含んでおり、明確な買いシグボルが出るまで様子見。 |
| 12/17 12:26 | ⚪ HOLD | 7,266,358 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近は高値圏での小幅なもみ合いであり、明確な押し目を待つため様子見。 |
| 12/17 12:21 | ⚪ HOLD | 7,263,052 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的には上値が重く、キャッシュポジションで様子見します。 |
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
