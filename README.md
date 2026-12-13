# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 08:14:58 JST` / 状態更新: `2026-12-14 08:10:10 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,719,741 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 317（監視ログ 18240 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 08:10 | ⚪ HOLD | 7,732,593 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがダウントレンドのためキャッシュ保有時は新規買付を見送りホールドします。 |
| 12/14 08:05 | ⚪ HOLD | 7,746,988 | 0.00 | 49,928.05 | 0.83 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が横ばいでMACDヒストグラムもマイナス。15分足でもSMA5<SMA20、MACD負圏であり買い条件未達のため様子見。 |
| 12/14 08:01 | ⚪ HOLD | 7,719,648 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、マクロの下落リスクがあるため、キャッシュ保有時は新規買付を見送りHOLDとします。 |
| 12/14 07:56 | ⚪ HOLD | 7,722,994 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足がトレンドなし（SIDEWAYS）かつMACDヒストグラムが負のため、買い条件を満たさず待機。 |
| 12/14 07:51 | ⚪ HOLD | 7,722,927 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がトレンドレスで、15分足のMACDヒストグラムがマイナスかつSMA5<SMA20のため、条件を満たさず様子見。 |
| 12/14 07:45 | ⚪ HOLD | 7,718,653 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムがマイナス圏で条件不一致のため待機します。 |
| 12/14 07:41 | ⚪ HOLD | 7,720,589 | 0.00 | 49,928.05 | 0.85 | [gemini-3.6-flash] 1時間足レンジかつMACD陰転中、15分足もSMA5<SMA20・MACD負のため買い条件を満たさず静観。 |
| 12/14 07:36 | ⚪ HOLD | 7,723,217 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムが負のため、買い条件を満たさず様子見 |
| 12/14 07:31 | ⚪ HOLD | 7,709,065 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中のため新規買いは見送り、現金保有で待機します。 |
| 12/14 07:26 | ⚪ HOLD | 7,692,207 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドかつMACDヒストグラムが負のため、新規買いは見送り様子見。 |
| 12/14 07:20 | ⚪ HOLD | 7,692,176 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 現金保有中で1時間足がDOWNTRENDのため、ルールに基づき買いを見送りホールドします。 |
| 12/14 07:15 | ⚪ HOLD | 7,699,066 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で、15分足もSMA5<SMA20かつMACD負のため、買い条件を満たさず様子見。 |
| 12/14 07:11 | ⚪ HOLD | 7,699,065 | 0.00 | 49,928.05 | 0.92 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドであり、15分足でもSMA5<SMA20かつMACD陰線のためルールに従い静観。 |
| 12/14 07:06 | ⚪ HOLD | 7,729,065 | 0.00 | 49,928.05 | 0.90 | [gemini-3.6-flash] 1時間足はレンジ傾向かつMACD陰転中で、15分足もSMA5<SMA20かつMACDヒストグラムが負のため、買い条件を満たさず静観。 |
| 12/14 07:00 | ⚪ HOLD | 7,738,701 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足トレンドがサイドウェイズかつMACDヒストグラムがマイナスであり、買い条件を満たさないため様子見。 |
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
