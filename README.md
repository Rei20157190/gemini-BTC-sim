# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-19 02:45:27 JST` / 状態更新: `2026-12-19 02:45:26 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,515.91 円** |
| **損益（初期 50,000 円比）** | 📉 **-484.09 円（-0.97%）** |
| **最新 BTC/JPY 価格** | 7,395,306 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00669515 BTC |
| **平均取得単価** | 7,371,410 円 |
| **損切り / 利確ライン** | 7,285,000 円 / 7,472,500 円 |
| **判定回数（BUY / SELL / HOLD）** | 2 / 1 / 307（監視ログ 8480 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/19 02:45 | ⚪ HOLD | 7,395,306 | 0.00 | 49,515.91 | 0.82 | [合議 3/3 HOLD (3.5-flash:HOLD, 3.6-flash:HOLD, 3.6-flash:HOLD)] 1時間足・15分足ともに上昇トレンド継続。15分足での反発（+0.76%）を確認しMACDも順調なためHOLDで利伸ばしを継続。 |
| 12/19 02:40 | 🟢 BUY | 7,362,564 | 59.22 | 49,279.56 | 0.72 | [合議 2/3 BUY (Hydrogen:BUY, 3.6-flash:BUY, 3.5-flash-lite:HOLD)] 1時間足上昇トレンド下で15分足が出来高減の押し目を経てSMA5を上抜け反発。直近高値圏への続伸を狙い買い。 |
| 12/19 02:30 | ⚪ HOLD | 7,332,347 | 0.00 | 49,352.69 | 0.76 | [gemini-decision-2] 確率判定 BUY:23% / SELL:1% / HOLD:76% (RR:28%) |
| 12/19 02:26 | ⚪ HOLD | 7,345,536 | 0.00 | 49,352.69 | 0.80 | [gemini-decision-2] 確率判定 BUY:19% / SELL:1% / HOLD:80% (RR:22%) |
| 12/19 02:21 | ⚪ HOLD | 7,339,062 | 0.00 | 49,352.69 | 0.82 | [gemini-decision-2] 確率判定 BUY:18% / SELL:1% / HOLD:82% (RR:18%) |
| 12/19 02:15 | ⚪ HOLD | 7,333,897 | 0.00 | 49,352.69 | 0.77 | [gemini-decision-2] 確率判定 BUY:22% / SELL:1% / HOLD:77% (RR:26%) |
| 12/19 02:11 | ⚪ HOLD | 7,331,884 | 0.00 | 49,352.69 | 0.75 | [gemini-decision-2] 確率判定 BUY:24% / SELL:1% / HOLD:75% (RR:25%) |
| 12/19 02:06 | ⚪ HOLD | 7,350,000 | 0.00 | 49,352.69 | 0.77 | [gemini-decision-2] 確率判定 BUY:22% / SELL:1% / HOLD:77% (RR:21%) |
| 12/19 02:01 | ⚪ HOLD | 7,359,398 | 0.00 | 49,352.69 | 0.71 | [gemini-decision-2] 確率判定 BUY:28% / SELL:1% / HOLD:71% (RR:23%) |
| 12/19 01:56 | ⚪ HOLD | 7,373,441 | 0.00 | 49,352.69 | 0.85 | [gemini-decision-2] 確率判定 BUY:14% / SELL:1% / HOLD:85% (RR:12%) |
| 12/19 01:51 | ⚪ HOLD | 7,390,430 | 0.00 | 49,352.69 | 0.88 | [gemini-decision-2] 確率判定 BUY:11% / SELL:1% / HOLD:88% (RR:10%) |
| 12/19 01:45 | ⚪ HOLD | 7,411,223 | 0.00 | 49,352.69 | 0.86 | [gemini-decision-2] 確率判定 BUY:13% / SELL:1% / HOLD:86% (RR:10%) |
| 12/19 01:41 | ⚪ HOLD | 7,364,516 | 0.00 | 49,352.69 | 0.78 | [gemini-decision-2] 確率判定 BUY:21% / SELL:1% / HOLD:78% (RR:16%) |
| 12/19 01:36 | ⚪ HOLD | 7,365,001 | 0.00 | 49,352.69 | 0.81 | [gemini-decision-2] 確率判定 BUY:18% / SELL:1% / HOLD:81% (RR:15%) |
| 12/19 01:31 | ⚪ HOLD | 7,399,634 | 0.00 | 49,352.69 | 0.88 | [gemini-decision-2] 確率判定 BUY:11% / SELL:1% / HOLD:88% (RR:9%) |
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
