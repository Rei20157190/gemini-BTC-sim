# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 10:29:49 JST` / 状態更新: `2026-12-17 10:26:03 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,267.26 円** |
| **損益（初期 50,000 円比）** | 📉 **-732.74 円（-1.47%）** |
| **最新 BTC/JPY 価格** | 7,240,000 円 |
| **現金残高（JPY）** | 49,267.26 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 6 / 6 / 1214（監視ログ 41312 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 10:26 | ⚪ HOLD | 7,245,276 | 0.00 | 49,267.26 | 0.66 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇傾向だが、15分足RSIが74.76、BB位置113.9%と過熱感あり。手数料考慮し高値掴みを避け押し目を待つ。 |
| 12/17 10:21 | ⚪ HOLD | 7,214,355 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限（99%）付近でRSIが68と買われすぎ水準。追随買いのリスクが高いため様子見。 |
| 12/17 10:15 | ⚪ HOLD | 7,221,965 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] RSIが70.66と買われすぎ水準でボリンジャーバンドの上限に達しているため、新規買いは見送り様子見。 |
| 12/17 10:10 | ⚪ HOLD | 7,235,965 | 0.00 | 49,267.26 | 0.65 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが73.69と買われすぎ水準かつボリンジャーバンドの上限を超えており、高値追いリスクが高いため様子見。 |
| 12/17 10:06 | ⚪ HOLD | 7,262,576 | 0.00 | 49,267.26 | 0.80 | [gemini-3.5-flash-lite] RSIが76.22と買われすぎ水準にあり、ボリンジャーバンドの上限（130.8%）を超過しているため押し目を待ちます。 |
| 12/17 10:01 | ⚪ HOLD | 7,238,517 | 0.00 | 49,267.26 | 0.76 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが73.95と買われすぎ水準に達しており、ボリンジャーバンド上限を超過しているため新規買いは見送り様子見。 |
| 12/17 10:01 | ⚪ HOLD | 7,204,512 | 0.00 | 49,267.26 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがRSIが約70と買われ過ぎであり、ボリンジャーバンド上限を超過しているため追撃買いは控え様子見。 |
| 12/17 09:56 | ⚪ HOLD | 7,187,062 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限に達しRSIも買われすぎ領域のため、一旦様子見します。 |
| 12/17 09:51 | ⚪ HOLD | 7,182,595 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に近づきRSIが買われ過ぎ領域にあるため、押し目を待つ。 |
| 12/17 09:45 | ⚪ HOLD | 7,205,837 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限を超過しRSIも73と買われ過ぎのため、追随買いを控え様子見。 |
| 12/17 09:40 | ⚪ HOLD | 7,197,727 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] RSIが72.21と買われすぎ水準でボリンジャーバンドの上限を超えており、追随買いはリスクが高いため様子見。 |
| 12/17 09:35 | ⚪ HOLD | 7,215,520 | 0.00 | 49,267.26 | 0.72 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが73超と買われ過ぎ領域に達し、ボリンジャーバンド上限も突破しているため、新規買いは見送り様子見。 |
| 12/17 09:34 | ⚪ HOLD | 7,185,601 | 0.00 | 49,267.26 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが70を超えボリンジャーバンドの上限に達しており、買われ過ぎ感があるため様子見 |
| 12/17 09:31 | ⚪ HOLD | 7,160,042 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に近づき過熱気味、また出来高が低調なため様子見。 |
| 12/17 09:28 | ⚪ HOLD | 7,143,776 | 0.00 | 49,267.26 | 0.53 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇傾向だが、15分足BB位置77.4%・MACD負圏で上値余地が限定的。ATR0.44%に対し往復コスト約0.28%が重く、弱気ニュースもあるため様子見。 |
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
