# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 02:59:46 JST` / 状態更新: `2026-12-15 02:57:54 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,536,591 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 547（監視ログ 24364 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 02:57 | ⚪ HOLD | 7,534,368 | 0.00 | 49,928.05 | 0.57 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレンド継続中であり、ボリンジャーバンド下限付近だが明確な反発シグナル確認まで様子見。 |
| 12/15 02:54 | ⚪ HOLD | 7,564,246 | 0.00 | 49,928.05 | 0.75 | [gemini-3.6-flash] 1時間足・15分足ともに下降トレンドが継続中であり、明確な下げ止まりや反転シグナルが確認できないため静観します。 |
| 12/15 02:45 | ⚪ HOLD | 7,574,013 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントトレンドであり、MACDも下向きのため、安易な押し目買いは見送り様子見とする。 |
| 12/15 02:41 | ⚪ HOLD | 7,582,622 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、マクロ的にも上値が重いため様子見を継続する。 |
| 12/15 02:36 | ⚪ HOLD | 7,568,859 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、MACDヒストグラムも負のため、様子見を継続。 |
| 12/15 02:31 | ⚪ HOLD | 7,548,412 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャーバンド下限近辺だが、モメンタムが弱いため様子見する。 |
| 12/15 02:26 | ⚪ HOLD | 7,566,942 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドでMACDも下落優勢のため、様子見を継続。 |
| 12/15 02:21 | ⚪ HOLD | 7,564,444 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でMACDも弱気。下値模索の最中のため今回は様子見（HOLD）とします。 |
| 12/15 02:15 | ⚪ HOLD | 7,559,285 | 0.00 | 49,928.05 | 0.40 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中で下値模索中。ボリンジャーバンド下限付近だが明確な反転シグナルがなく様子見。 |
| 12/15 02:11 | ⚪ HOLD | 7,557,787 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドでMACD下落継続中。下位足ボリンジャーバンド下限付近だが明確な反発確認まで様子見。 |
| 12/15 02:06 | ⚪ HOLD | 7,567,352 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱気。ボリンジャーバンド下限に近づくも明確な反転シグナル未確認のため様子見。 |
| 12/15 02:01 | ⚪ HOLD | 7,581,209 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、下落後のボラティリティも高いため、様子見を継続する。 |
| 12/15 01:55 | ⚪ HOLD | 7,566,147 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレント継続中で直近も急落中。ボリンジャーバンド下限付近だが明確な反発シグナル確認まで様子見。 |
| 12/15 01:50 | ⚪ HOLD | 7,539,769 | 0.00 | 49,928.05 | 0.63 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンド、15分足も安値圏を下ヒゲなし・出来高増で下落中のため反発確認まで様子見。 |
| 12/15 01:45 | ⚪ HOLD | 7,572,872 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で直近も急落しており、リスク回避のため様子見する。 |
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
