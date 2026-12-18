# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-18 12:45:07 JST` / 状態更新: `2026-12-18 12:44:56 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,352.69 円** |
| **損益（初期 50,000 円比）** | 📉 **-647.31 円（-1.29%）** |
| **最新 BTC/JPY 価格** | 7,193,278 円 |
| **現金残高（JPY）** | 49,352.69 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 1 / 1 / 143（監視ログ 3990 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/18 12:41 | ⚪ HOLD | 7,184,904 | 0.00 | 49,352.69 | 0.82 | [gemini-decision-2] 確率判定 BUY:16% / SELL:1% / HOLD:83% (RR:17%) |
| 12/18 12:36 | ⚪ HOLD | 7,189,226 | 0.00 | 49,352.69 | 0.86 | [gemini-decision-2] 確率判定 BUY:13% / SELL:1% / HOLD:86% (RR:13%) |
| 12/18 12:32 | ⚪ HOLD | 7,185,540 | 0.00 | 49,352.69 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドであり、15分足での反発も限定的。上昇優位性が低いため静観。 |
| 12/18 12:31 | ⚪ HOLD | 7,230,000 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:9%) |
| 12/18 12:26 | ⚪ HOLD | 7,169,150 | 0.00 | 49,352.69 | 0.91 | [gemini-decision-2] 確率判定 BUY:8% / SELL:1% / HOLD:91% (RR:9%) |
| 12/18 12:21 | ⚪ HOLD | 7,177,162 | 0.00 | 49,352.69 | 0.90 | [gemini-decision-2] 確率判定 BUY:9% / SELL:1% / HOLD:90% (RR:10%) |
| 12/18 12:15 | ⚪ HOLD | 7,168,671 | 0.00 | 49,352.69 | 0.92 | [gemini-decision-2] 確率判定 BUY:8% / SELL:1% / HOLD:91% (RR:7%) |
| 12/18 12:11 | ⚪ HOLD | 7,171,339 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:12%) |
| 12/18 12:06 | ⚪ HOLD | 7,194,662 | 0.00 | 49,352.69 | 0.90 | [gemini-decision-2] 確率判定 BUY:9% / SELL:1% / HOLD:90% (RR:8%) |
| 12/18 12:01 | ⚪ HOLD | 7,194,098 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:10%) |
| 12/18 11:56 | ⚪ HOLD | 7,182,995 | 0.00 | 49,352.69 | 0.88 | [gemini-decision-2] 確率判定 BUY:11% / SELL:1% / HOLD:88% (RR:13%) |
| 12/18 11:51 | ⚪ HOLD | 7,170,566 | 0.00 | 49,352.69 | 0.90 | [gemini-decision-2] 確率判定 BUY:9% / SELL:1% / HOLD:90% (RR:11%) |
| 12/18 11:45 | ⚪ HOLD | 7,158,315 | 0.00 | 49,352.69 | 0.87 | [gemini-decision-2] 確率判定 BUY:12% / SELL:1% / HOLD:87% (RR:13%) |
| 12/18 11:41 | ⚪ HOLD | 7,174,115 | 0.00 | 49,352.69 | 0.85 | [gemini-decision-2] 確率判定 BUY:14% / SELL:1% / HOLD:85% (RR:16%) |
| 12/18 11:36 | ⚪ HOLD | 7,164,812 | 0.00 | 49,352.69 | 0.89 | [gemini-decision-2] 確率判定 BUY:10% / SELL:1% / HOLD:89% (RR:11%) |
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
