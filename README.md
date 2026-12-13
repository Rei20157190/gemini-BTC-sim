# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 01:59:42 JST` / 状態更新: `2026-12-14 01:56:05 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,693,601 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 242（監視ログ 16150 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 01:56 | ⚪ HOLD | 7,695,153 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 上位足トレンドがDOWNTRENDでありキャッシュ保有時は買い禁止ルールに該当するため、待機します。 |
| 12/14 01:50 | ⚪ HOLD | 7,689,574 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドでキャッシュ保有中のため新規BUYは見送り。15分足もモメンタム低下中で様子見。 |
| 12/14 01:45 | ⚪ HOLD | 7,682,000 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、ルールに基づきキャッシュ保有時は買いを見送るためHOLD。 |
| 12/14 01:44 | ⚪ HOLD | 7,682,000 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足が下降トレンド中でキャッシュ保有時は買い禁止のルールに従い、安全に様子見します。 |
| 12/14 01:39 | ⚪ HOLD | 7,663,771 | 0.00 | 49,928.05 | 0.90 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足がDOWNTRENDかつMACDマイナスで、15分足もSMA5<SMA20・RSI34.7と下落基調のため、安全のためHOLD。 |
| 12/14 01:36 | ⚪ HOLD | 7,695,635 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドのため現金保有時は買いを見送ります。 |
| 12/14 01:30 | ⚪ HOLD | 7,708,701 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 上位足がDOWNTRENDであり、ルールに従い現金保有時はBUY禁止のため待機します。 |
| 12/14 01:26 | ⚪ HOLD | 7,713,241 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDのため、現金保有時は新規BUYを見送りHOLDとします。 |
| 12/14 01:21 | ⚪ HOLD | 7,709,135 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDのためキャッシュを保持し新規買いは見送ります。 |
| 12/14 01:15 | ⚪ HOLD | 7,731,777 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足トレンドがダウントレンドのためキャッシュポジションを維持し、新規の買いは見送ります。 |
| 12/14 01:11 | ⚪ HOLD | 7,720,031 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 上位足がダウントレンド中のためルールに従い買いを見送り現金で待機します。 |
| 12/14 01:06 | ⚪ HOLD | 7,720,000 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 上位足1時間トレンドがDOWNTRENDのため、現金保有時はBUY禁止ルールに従いHOLDとします。 |
| 12/14 01:01 | ⚪ HOLD | 7,722,668 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 現金保有中で1時間足がDOWNTRENDのため、ルールに基づきBUYを見送り静観します。 |
| 12/14 00:57 | ⚪ HOLD | 7,719,065 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足が下降トレンド中のため新規買は見送り、現金保有で様子見します。 |
| 12/14 00:52 | ⚪ HOLD | 7,708,651 | 0.00 | 49,928.05 | 0.85 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足がDOWNTRENDでMACDヒストグラムも負値。出来高も乏しく下落局面のため買いを見送る。 |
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
