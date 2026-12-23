# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-23 11:29:55 JST` / 状態更新: `2026-12-23 11:29:54 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,990.79 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,009.21 円（-2.02%）** |
| **最新 BTC/JPY 価格** | 7,556,925 円 |
| **現金残高（JPY）** | 29,689.89 円 |
| **BTC 保有量** | 0.00255657 BTC |
| **平均取得単価** | 7,742,130 円 |
| **損切り / 利確ライン** | 7,380,000 円 / 7,925,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 10 / 13 / 1567（監視ログ 43395 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の売買履歴（BUY / SELL のみ・最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/23 08:43 | 🟢 BUY | 7,732,839 | 23.75 | 49,455.48 | 0.71 | [合議 3/3 BUY 40% (Helium:BUY, Hydrogen:BUY, 3.5-flash-lite:BUY)] 上位足は上昇トレンド中であり、直近の押し目局面で部分的な買いエントリーを実施し押し目買いを狙います。 |
| 12/23 06:05 | 🔴 SELL | 7,632,203 | 0.96 | 49,483.16 | 0.83 | [合議 3/3 SELL 50% (Hydrogen:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] RSIが84.5と過熱感が高くBB上限を突破。含み益+3.7%に達したため規律に従い半値を利確して利益確保。 |
| 12/23 05:52 | 🔴 SELL | 7,579,556 | 0.95 | 49,478.78 | 0.79 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] RSIが82.5と過熱感が高くBB上限を超過。含み益+3.1%の確実な利確のためポジションの半値を利益確定。 |
| 12/23 05:41 | 🔴 SELL | 7,541,383 | 1.89 | 49,471.92 | 0.78 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, Hydrogen:SELL)] RSIが79.3と過熱感を示しBB上限を超越した急上昇のため、利確ルールに基づき保有量の50%を部分利益確定。 |
| 12/23 05:29 | 🔴 SELL | 7,516,443 | 3.76 | 49,463.72 | 0.81 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] RSIが78超えと買われすぎ水準に達し、ボリンジャーバンド上限を大きく突破したため、利益の一部を確定。 |
| 12/23 05:29 | 🔴 SELL | 7,475,625 | 7.48 | 49,434.01 | 0.76 | [合議 3/3 SELL 50% (Helium:SELL, Hydrogen:SELL, 3.5-flash-lite:SELL)] RSIが76超でボリンジャーバンドの上限を超過。含み益が出ており、部分利食いを行って利益を確定。 |
| 12/23 05:27 | 🔴 SELL | 7,443,575 | 14.90 | 49,389.26 | 0.76 | [合議 3/3 SELL 50% (Hydrogen:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] RSIが73を超えボリンジャーバンドの上限に達したため、一部利益確定を実施します。 |
| 12/22 23:36 | 🟢 BUY | 7,352,166 | 29.48 | 49,091.57 | 0.68 | [合議 3/3 BUY 50% (Helium:BUY, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 上位足が上昇トレンドで短期的にも反発傾向。打診買いとして資金の50%で新規買いエントリー。 |
| 12/22 20:58 | 🔴 SELL | 7,312,113 | 29.58 | 49,126.13 | 1.00 | [緊急自動損切り] 売気配(7313576円) <= 損切りライン(7320959円) |
| 12/22 16:28 | 🟢 BUY | 7,261,268 | 29.41 | 48,979.41 | 0.65 | [合議 3/3 BUY 50% (Helium:BUY, 3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] 1時間足は上昇トレンド維持。15分足は出来高減少しつつボリンジャー下限付近(22.3%)で下げ渋り。押し目形成と判断し資金の40%で初回打診買い、下振れ時は余力資金でナンピン余地を残す。 |
| 12/21 13:14 | 🔴 SELL | 7,354,202 | 44.08 | 49,013.73 | 1.00 | [緊急自動損切り] 売気配(7355673円) <= 損切りライン(7440315円) |
| 12/21 13:14 | 🟢 BUY | 7,351,470 | 14.79 | 49,036.82 | 0.70 | [合議 2/3 BUY 50% (Helium:HOLD, 3.5-flash:BUY, 3.5-flash-lite:BUY)] RSIが25.3と売られ過ぎ水準に達しボリンジャーバンド下限付近にあるため、平均取得単価引き下げを狙い半分を買い増し。 |
| 12/21 07:47 | 🟢 BUY | 7,419,026 | 29.59 | 49,277.78 | 0.75 | [合議 2/3 BUY 50% (Helium:HOLD, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 15分足RSIが23.38と極度の売られすぎであり、BB下限を下回る反発狙い局面。打診買いとして資金の50%で買いエントリー。 |
| 12/21 06:38 | 🔴 SELL | 7,500,936 | 44.31 | 49,312.81 | 1.00 | [緊急自動損切り] 売気配(7502436円) <= 損切りライン(7606004円) |
| 12/21 06:38 | 🟢 BUY | 7,507,718 | 14.92 | 49,382.24 | 0.73 | [合議 2/3 BUY 50% (Helium:HOLD, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 1時間足は上昇トレンド中で、15分足RSIが36と売られ過ぎ。ボリンジャー下限付近での押し目買いを実施。 |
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
