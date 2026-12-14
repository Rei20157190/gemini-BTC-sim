# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 23:45:03 JST` / 状態更新: `2026-12-14 23:41:25 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,570,000 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 506（監視ログ 23317 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 23:41 | ⚪ HOLD | 7,590,000 | 0.00 | 49,928.05 | 0.40 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で、レンジ内での推移が続いており明確な優位性が乏しいため様子見。 |
| 12/14 23:36 | ⚪ HOLD | 7,608,359 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンジであり、ボリンジャーバンド上限付近のため様子見が賢明。 |
| 12/14 23:31 | ⚪ HOLD | 7,595,695 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で、ボラティリティとコストを考慮すると明確な優位性がないため様子見。 |
| 12/14 23:28 | ⚪ HOLD | 7,580,132 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足が下落トレンド中で、ボリンジャーバンド下限付近に位置するため様子見。 |
| 12/14 23:23 | ⚪ HOLD | 7,588,689 | 0.00 | 49,928.05 | 0.70 | [gemini-3.6-flash] 1時間足が下降トレンドであり、15分足も出来高過少（0.32）で明確な反転シグナルが見られないため静観。 |
| 12/14 23:15 | ⚪ HOLD | 7,589,195 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントトレンド中で明確な反転シグナルが見当たらないため様子見。 |
| 12/14 23:11 | ⚪ HOLD | 7,597,869 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、明確な方向性に欠けるため様子見。 |
| 12/14 23:06 | ⚪ HOLD | 7,592,571 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、取引コストを上回る明確な優位性がないため様子見。 |
| 12/14 22:58 | ⚪ HOLD | 7,601,550 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱含み、リスク資産への警戒感もあり様子見。 |
| 12/14 22:53 | ⚪ HOLD | 7,616,954 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャー上限に到達しており、手数料コストを考慮して様子見。 |
| 12/14 22:45 | ⚪ HOLD | 7,603,019 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、明確な方向性が欠けているため今回は見送り。 |
| 12/14 22:41 | ⚪ HOLD | 7,599,128 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンジでリスク資産に対する警戒感もあり、明確な優位性が確認できないため様子見。 |
| 12/14 22:36 | ⚪ HOLD | 7,602,850 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレントであり、マクロなリスク資産への警戒感も続くため様子見を継続する。 |
| 12/14 22:31 | ⚪ HOLD | 7,600,655 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、取引量も少なくなっているため、様子見を継続します。 |
| 12/14 22:26 | ⚪ HOLD | 7,591,834 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントトレンドであり、マクロ的にもリスク警戒感が強いため、様子見を継続。 |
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
