# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-18 01:44:59 JST` / 状態更新: `2026-12-18 01:44:58 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,000.00 円** |
| **損益（初期 50,000 円比）** | ➖ **+0.00 円（+0.00%）** |
| **最新 BTC/JPY 価格** | 7,375,606 円 |
| **現金残高（JPY）** | 50,000.00 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 0 / 0 / 16（監視ログ 425 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/18 01:41 | ⚪ HOLD | 7,377,562 | 0.00 | 50,000.00 | 0.64 | [gemini-decision-2] 確率判定 BUY:35% / SELL:1% / HOLD:64% (RR:27%) |
| 12/18 01:36 | ⚪ HOLD | 7,367,717 | 0.00 | 50,000.00 | 0.83 | [gemini-decision-2] 確率判定 BUY:16% / SELL:1% / HOLD:83% (RR:14%) |
| 12/18 01:31 | ⚪ HOLD | 7,362,905 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:85% (RR:17%) |
| 12/18 01:26 | ⚪ HOLD | 7,364,998 | 0.00 | 50,000.00 | 0.76 | [gemini-decision-2] 確率判定 BUY:24% / SELL:1% / HOLD:76% (RR:20%) |
| 12/18 01:21 | ⚪ HOLD | 7,349,391 | 0.00 | 50,000.00 | 0.86 | [gemini-decision-2] 確率判定 BUY:13% / SELL:1% / HOLD:86% (RR:12%) |
| 12/18 01:15 | ⚪ HOLD | 7,347,452 | 0.00 | 50,000.00 | 0.83 | [gemini-decision-2] 確率判定 BUY:16% / SELL:1% / HOLD:83% (RR:14%) |
| 12/18 01:11 | ⚪ HOLD | 7,355,536 | 0.00 | 50,000.00 | 0.83 | [gemini-decision-2] 確率判定 BUY:16% / SELL:1% / HOLD:83% (RR:15%) |
| 12/18 01:06 | ⚪ HOLD | 7,348,213 | 0.00 | 50,000.00 | 0.86 | [gemini-decision-2] 確率判定 BUY:13% / SELL:1% / HOLD:86% (RR:11%) |
| 12/18 01:01 | ⚪ HOLD | 7,349,999 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:10%) |
| 12/18 00:56 | ⚪ HOLD | 7,340,000 | 0.00 | 50,000.00 | 0.84 | [gemini-decision-2] 確率判定 BUY:15% / SELL:1% / HOLD:84% (RR:16%) |
| 12/18 00:51 | ⚪ HOLD | 7,355,024 | 0.00 | 50,000.00 | 0.82 | [gemini-decision-2] 確率判定 BUY:17% / SELL:1% / HOLD:82% (RR:14%) |
| 12/18 00:45 | ⚪ HOLD | 7,345,161 | 0.00 | 50,000.00 | 0.76 | [gemini-decision-2] 確率判定 BUY:23% / SELL:1% / HOLD:76% (RR:22%) |
| 12/18 00:41 | ⚪ HOLD | 7,331,342 | 0.00 | 50,000.00 | 0.66 | [gemini-decision-2] 確率判定 BUY:33% / SELL:1% / HOLD:66% (RR:30%) |
| 12/18 00:36 | ⚪ HOLD | 7,288,917 | 0.00 | 50,000.00 | 0.65 | [合議 1/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:BUY)] 1時間足は上昇傾向だが15分足で続落中かつ下ヒゲなし。15分足BB下限や1時間足SMA20付近での反発確認まで様子見。 |
| 12/18 00:36 | ⚪ HOLD | 7,317,049 | 0.00 | 50,000.00 | 0.76 | [gemini-decision-2] 確率判定 BUY:23% / SELL:1% / HOLD:76% (RR:23%) |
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
