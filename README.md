# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 21:45:02 JST` / 状態更新: `2026-12-14 21:41:24 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,584,472 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 483（監視ログ 22707 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 21:41 | ⚪ HOLD | 7,580,814 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、マクロ的にもリスク警戒感が強いため、様子見を継続。 |
| 12/14 21:36 | ⚪ HOLD | 7,579,840 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャーバンド下限近辺に位置。明確な反発シグナル確認まで様子見。 |
| 12/14 21:31 | ⚪ HOLD | 7,591,443 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、明確な反転シグナルや優位性が確認できないため様子見。 |
| 12/14 21:26 | ⚪ HOLD | 7,585,725 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンド中でMACDも弱く、リスク資産への警戒感もあるため様子見。 |
| 12/14 21:21 | ⚪ HOLD | 7,586,627 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で出来高も低いため、リスクを考慮し新規買いは見送り様子見。 |
| 12/14 21:15 | ⚪ HOLD | 7,585,828 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボラティリティも低いため、様子見を継続。 |
| 12/14 21:11 | ⚪ HOLD | 7,580,280 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で下値模索中。明確な反転シグナルや優位性が確認できないため様子見。 |
| 12/14 21:06 | ⚪ HOLD | 7,588,623 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、取引ボリュームも低迷しているため様子見とする。 |
| 12/14 21:01 | ⚪ HOLD | 7,590,000 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、下落圧力が継続しているため様子見とする。 |
| 12/14 20:56 | ⚪ HOLD | 7,608,244 | 0.00 | 49,928.05 | 0.40 | [gemini-3.5-flash-lite] 上位足はダウントレンジ継続中で明確な反転シグナルが乏しいため、様子見を継続。 |
| 12/14 20:51 | ⚪ HOLD | 7,595,225 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、下落圧力と出来高の低下が見られるため、様子見を継続する。 |
| 12/14 20:45 | ⚪ HOLD | 7,587,514 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、下落圧力とRSIの低迷から様子見が賢明。 |
| 12/14 20:43 | ⚪ HOLD | 7,572,496 | 0.00 | 49,928.05 | 0.66 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は下降トレンド、15分足も出来高増を伴う陰線で安値圏へ下落中。RSIは36台で下げ余地があり、往復コストを考慮し様子見。 |
| 12/14 20:41 | ⚪ HOLD | 7,600,495 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボラティリティも低下しているため、様子見を継続します。 |
| 12/14 20:36 | ⚪ HOLD | 7,599,996 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボラティリティも低いため、様子見とします。 |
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
