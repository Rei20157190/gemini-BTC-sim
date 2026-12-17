# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-18 05:45:08 JST` / 状態更新: `2026-12-18 05:44:46 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,861.80 円** |
| **損益（初期 50,000 円比）** | 📉 **-138.20 円（-0.28%）** |
| **最新 BTC/JPY 価格** | 7,444,898 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00669673 BTC |
| **平均取得単価** | 7,466,330 円 |
| **損切り / 利確ライン** | 7,382,500 円 / 7,525,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 1 / 0 / 58（監視ログ 1614 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/18 05:43 | 🟢 BUY | 7,457,370 | 60.00 | 49,930.00 | 0.65 | [合議 2/3 BUY (3.5-flash-lite:HOLD, 3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] 上位足は上昇トレンド中で押し目買いの好機。直近足で買収圧力が強まり、ATRに基づくリスクリワードも良好。 |
| 12/18 05:41 | ⚪ HOLD | 7,438,015 | 0.00 | 50,000.00 | 0.52 | [gemini-decision-2] 確率判定 BUY:47% / SELL:1% / HOLD:52% (RR:33%) |
| 12/18 05:36 | ⚪ HOLD | 7,441,049 | 0.00 | 50,000.00 | 0.55 | [gemini-decision-2] 確率判定 BUY:44% / SELL:1% / HOLD:55% (RR:34%) |
| 12/18 05:31 | ⚪ HOLD | 7,435,853 | 0.00 | 50,000.00 | 0.75 | [gemini-decision-2] 確率判定 BUY:24% / SELL:1% / HOLD:75% (RR:18%) |
| 12/18 05:11 | ⚪ HOLD | 7,399,691 | 0.00 | 50,000.00 | 0.85 | [gemini-decision-2] 確率判定 BUY:14% / SELL:1% / HOLD:85% (RR:12%) |
| 12/18 05:06 | ⚪ HOLD | 7,397,432 | 0.00 | 50,000.00 | 0.87 | [gemini-decision-2] 確率判定 BUY:12% / SELL:1% / HOLD:87% (RR:9%) |
| 12/18 05:01 | ⚪ HOLD | 7,404,998 | 0.00 | 50,000.00 | 0.90 | [gemini-decision-2] 確率判定 BUY:9% / SELL:1% / HOLD:90% (RR:10%) |
| 12/18 04:56 | ⚪ HOLD | 7,409,835 | 0.00 | 50,000.00 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:8%) |
| 12/18 04:51 | ⚪ HOLD | 7,410,500 | 0.00 | 50,000.00 | 0.85 | [gemini-decision-2] 確率判定 BUY:14% / SELL:1% / HOLD:85% (RR:9%) |
| 12/18 04:45 | ⚪ HOLD | 7,414,251 | 0.00 | 50,000.00 | 0.80 | [gemini-decision-2] 確率判定 BUY:19% / SELL:1% / HOLD:80% (RR:13%) |
| 12/18 04:41 | ⚪ HOLD | 7,413,147 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:12%) |
| 12/18 04:36 | ⚪ HOLD | 7,416,435 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:15%) |
| 12/18 04:30 | ⚪ HOLD | 7,412,053 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:14%) |
| 12/18 04:26 | ⚪ HOLD | 7,436,479 | 0.00 | 50,000.00 | 0.83 | [gemini-decision-2] 確率判定 BUY:17% / SELL:1% / HOLD:83% (RR:14%) |
| 12/18 04:21 | ⚪ HOLD | 7,451,836 | 0.00 | 50,000.00 | 0.68 | [gemini-decision-2] 確率判定 BUY:31% / SELL:1% / HOLD:68% (RR:33%) |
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
