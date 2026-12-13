# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 08:59:45 JST` / 状態更新: `2026-12-14 08:56:06 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,693,657 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 326（監視ログ 18495 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 08:56 | ⚪ HOLD | 7,697,677 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、15分足も下落モメンタム継続中のため、買いシグナル条件を満たさず見送り。 |
| 12/14 08:50 | ⚪ HOLD | 7,691,001 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中で現金保有時は買いを見送るルールのため、様子見を継続する。 |
| 12/14 08:45 | ⚪ HOLD | 7,700,829 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、キャッシュ保有中のためBUY条件を満たさず、手出しせずホールドします。 |
| 12/14 08:41 | ⚪ HOLD | 7,705,295 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、新規買い条件を満たさないためキャッシュで待機します。 |
| 12/14 08:36 | ⚪ HOLD | 7,708,441 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中であり、15分足もMACDヒストグラムが負のため買い条件を満たさない。様子見。 |
| 12/14 08:31 | ⚪ HOLD | 7,707,325 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足トレンドがDOWNTRENDであり、ルールに従いキャッシュ保有時は買いを見送ります。 |
| 12/14 08:26 | ⚪ HOLD | 7,706,034 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 上位足がDOWNTRENDであり、キャッシュ保有中のため新規買いは見送り様子見。 |
| 12/14 08:21 | ⚪ HOLD | 7,712,644 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送る。モメンタム不十分。 |
| 12/14 08:15 | ⚪ HOLD | 7,719,740 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDのためルールに基づき買いを見送り、現金保有で様子見します。 |
| 12/14 08:10 | ⚪ HOLD | 7,732,593 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがダウントレンドのためキャッシュ保有時は新規買付を見送りホールドします。 |
| 12/14 08:05 | ⚪ HOLD | 7,746,988 | 0.00 | 49,928.05 | 0.83 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が横ばいでMACDヒストグラムもマイナス。15分足でもSMA5<SMA20、MACD負圏であり買い条件未達のため様子見。 |
| 12/14 08:01 | ⚪ HOLD | 7,719,648 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレンドであり、マクロの下落リスクがあるため、キャッシュ保有時は新規買付を見送りHOLDとします。 |
| 12/14 07:56 | ⚪ HOLD | 7,722,994 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足がトレンドなし（SIDEWAYS）かつMACDヒストグラムが負のため、買い条件を満たさず待機。 |
| 12/14 07:51 | ⚪ HOLD | 7,722,927 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がトレンドレスで、15分足のMACDヒストグラムがマイナスかつSMA5<SMA20のため、条件を満たさず様子見。 |
| 12/14 07:45 | ⚪ HOLD | 7,718,653 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムがマイナス圏で条件不一致のため待機します。 |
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
