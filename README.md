# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-19 00:59:59 JST` / 状態更新: `2026-12-19 00:59:57 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,352.69 円** |
| **損益（初期 50,000 円比）** | 📉 **-647.31 円（-1.29%）** |
| **最新 BTC/JPY 価格** | 7,339,000 円 |
| **現金残高（JPY）** | 49,352.69 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 1 / 1 / 287（監視ログ 7953 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/19 00:56 | ⚪ HOLD | 7,289,626 | 0.00 | 49,352.69 | 0.75 | [gemini-decision-2] 確率判定 BUY:24% / SELL:1% / HOLD:75% (RR:18%) |
| 12/19 00:51 | ⚪ HOLD | 7,300,000 | 0.00 | 49,352.69 | 0.85 | [gemini-decision-2] 確率判定 BUY:13% / SELL:1% / HOLD:85% (RR:11%) |
| 12/19 00:45 | ⚪ HOLD | 7,278,809 | 0.00 | 49,352.69 | 0.85 | [gemini-decision-2] 確率判定 BUY:14% / SELL:1% / HOLD:85% (RR:14%) |
| 12/19 00:41 | ⚪ HOLD | 7,260,540 | 0.00 | 49,352.69 | 0.88 | [gemini-decision-2] 確率判定 BUY:11% / SELL:1% / HOLD:88% (RR:12%) |
| 12/19 00:36 | ⚪ HOLD | 7,285,352 | 0.00 | 49,352.69 | 0.90 | [gemini-decision-2] 確率判定 BUY:9% / SELL:1% / HOLD:90% (RR:8%) |
| 12/19 00:31 | ⚪ HOLD | 7,290,187 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:8%) |
| 12/19 00:27 | ⚪ HOLD | 7,327,696 | 0.00 | 49,352.69 | 0.80 | [gemini-decision-2] 確率判定 BUY:19% / SELL:2% / HOLD:80% (RR:15%) |
| 12/19 00:22 | ⚪ HOLD | 7,290,169 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:10%) |
| 12/19 00:21 | ⚪ HOLD | 7,288,391 | 0.00 | 49,352.69 | 0.71 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドかつ日銀利上げ等の弱気ニュース下で、15分足BB上限(97.6%)に出来高減(0.39倍)で到達。高値掴みを避け様子見。 |
| 12/19 00:18 | ⚪ HOLD | 7,288,615 | 0.00 | 49,352.69 | 0.63 | [合議 3/3 HOLD (3.5-flash:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 15分足は急伸し上位BB付近だが、1時間足は下降トレンド。出来高も減少傾向で押し目を待つのが賢明。 |
| 12/19 00:15 | ⚪ HOLD | 7,257,000 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:11%) |
| 12/19 00:11 | ⚪ HOLD | 7,260,259 | 0.00 | 49,352.69 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:15%) |
| 12/19 00:06 | ⚪ HOLD | 7,240,479 | 0.00 | 49,352.69 | 0.88 | [gemini-decision-2] 確率判定 BUY:11% / SELL:1% / HOLD:88% (RR:14%) |
| 12/19 00:01 | ⚪ HOLD | 7,242,651 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:11%) |
| 12/18 23:56 | ⚪ HOLD | 7,232,032 | 0.00 | 49,352.69 | 0.86 | [gemini-decision-2] 確率判定 BUY:12% / SELL:1% / HOLD:86% (RR:14%) |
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
