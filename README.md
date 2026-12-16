# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 07:59:57 JST` / 状態更新: `2026-12-17 07:57:00 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,267.26 円** |
| **損益（初期 50,000 円比）** | 📉 **-732.74 円（-1.47%）** |
| **最新 BTC/JPY 価格** | 7,119,963 円 |
| **現金残高（JPY）** | 49,267.26 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 6 / 6 / 1181（監視ログ 40464 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 07:57 | ⚪ HOLD | 7,123,622 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中であり、直近ローソク足で下落しているため様子見とする。 |
| 12/17 07:51 | ⚪ HOLD | 7,104,528 | 0.00 | 49,267.26 | 0.50 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足がダウントレンドであり、直近ローソク足で急落が発生したため様子見する。 |
| 12/17 07:51 | ⚪ HOLD | 7,130,000 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントendで、直近も上値が重いため様子見。明確なシグナルを待つ。 |
| 12/17 07:45 | ⚪ HOLD | 7,143,394 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中であり、RSIが約68と買われすぎに近づいているため新規買いは見送り様子見。 |
| 12/17 07:41 | ⚪ HOLD | 7,163,876 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] RSIが71を超えて買われ過ぎ圏にあり、ボリンジャーバンド上限に近づいているため新規買いは見送り様子見。 |
| 12/17 07:36 | ⚪ HOLD | 7,163,035 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] RSIが72以上と買われ過ぎ領域にあり、ボリンジャーバンド上部に近づいているため新規買いは見送り様子見。 |
| 12/17 07:31 | ⚪ HOLD | 7,155,630 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] RSIが70を超えて買われ過ぎ圏にあり、ボリンジャーバンドの上限に近づいているため新規買いは見送り様子見。 |
| 12/17 07:26 | ⚪ HOLD | 7,135,500 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で短期的には高値圏だがモメンタムが低下しているため、様子見します。 |
| 12/17 07:21 | ⚪ HOLD | 7,135,500 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、短期的にもボリンジャーバンド上限付近で上値が重いため様子見。 |
| 12/17 07:15 | ⚪ HOLD | 7,146,981 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 15分足RSIが約69.5と買われすぎ圏に近く、上位足トレンドは下落中のため慎重に様子見します。 |
| 12/17 07:11 | ⚪ HOLD | 7,133,700 | 0.00 | 49,267.26 | 0.40 | [gemini-3.5-flash-lite] 上位足は下降トレンドであり、短期的にもボリンジャーバンド上限付近のため新規買いは様子見します。 |
| 12/17 07:06 | ⚪ HOLD | 7,137,761 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、RSIやボリンジャーバンド上限付近で過熱気味のため新規買いは見送り様子見。 |
| 12/17 07:01 | ⚪ HOLD | 7,135,479 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドであり、RSIやボリンジャーバンドの位置から様子見が賢明。 |
| 12/17 06:56 | ⚪ HOLD | 7,143,581 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 15分足RSIが70を超えて買われ過ぎ圏にあり、上位足がダウントレンドのため新規買いは見送り様子見。 |
| 12/17 06:50 | ⚪ HOLD | 7,138,185 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンド中であり、RSIが69.15と高めで買われ過ぎ感があるため、慎重に様子見。 |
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
