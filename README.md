# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 06:29:59 JST` / 状態更新: `2026-12-17 06:27:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,267.26 円** |
| **損益（初期 50,000 円比）** | 📉 **-732.74 円（-1.47%）** |
| **最新 BTC/JPY 価格** | 7,135,679 円 |
| **現金残高（JPY）** | 49,267.26 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 6 / 6 / 1162（監視ログ 39954 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 06:27 | ⚪ HOLD | 7,159,051 | 0.00 | 49,267.26 | 0.67 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが71.9と買われすぎ水準にあり、上位足がダウントレンドのため新規買いはリスクが高く見送り。 |
| 12/17 06:26 | ⚪ HOLD | 7,127,774 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 15分足のボリンジャーバンド上限近辺かつ上位足がダウントレンドのため新規買いは見送り、様子見。 |
| 12/17 06:21 | ⚪ HOLD | 7,102,827 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中でボラティリティもあり、様子見が賢明。 |
| 12/17 06:16 | ⚪ HOLD | 7,103,982 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、現在の買いシグナルに十分な優位性が認められないため様子見。 |
| 12/17 06:11 | ⚪ HOLD | 7,109,077 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限近辺かつ上位足がダウントレントのため、新規買いは見送り様子見。 |
| 12/17 06:06 | ⚪ HOLD | 7,105,000 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中であり、短期的にもボリンジャーバンドの上限近辺のため様子見。 |
| 12/17 06:01 | ⚪ HOLD | 7,096,345 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中であり、短期のボリンジャーバンド上限付近かつ出来高低調なため様子見。 |
| 12/17 05:56 | ⚪ HOLD | 7,107,808 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で、ボリンジャーバンドの上限近辺かつニュースも弱気なため様子見。 |
| 12/17 05:51 | ⚪ HOLD | 7,107,808 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限近辺かつ上位足がダウントレンドのため、様子見を継続。 |
| 12/17 05:45 | ⚪ HOLD | 7,103,132 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 1h足はダウントレンド中であり、15分足のボリンジャーバンド上限近辺で上値が重いため様子見。 |
| 12/17 05:41 | ⚪ HOLD | 7,103,251 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中であり、ボリンジャーバンドの上限付近に位置するため様子見。 |
| 12/17 05:36 | ⚪ HOLD | 7,126,321 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 1h足のトレンドは下落中でボリンジャー上限付近に達しており、慎重に様子見します。 |
| 12/17 05:31 | ⚪ HOLD | 7,113,755 | 0.00 | 49,267.26 | 0.00 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で、ボリンジャーバンドの上限付近に位置しておりリスクが高いため様子見。 |
| 12/17 05:26 | ⚪ HOLD | 7,096,781 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドで15分足のボリンジャーバンド上限近辺にあり、新規買いは見送る。 |
| 12/17 05:21 | ⚪ HOLD | 7,096,781 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、ボリンジャーバンドの上限付近に位置するため様子見する。 |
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
