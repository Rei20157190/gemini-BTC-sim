# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 07:44:54 JST` / 状態更新: `2026-12-15 07:44:42 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,773.35 円** |
| **損益（初期 50,000 円比）** | 📉 **-226.65 円（-0.45%）** |
| **最新 BTC/JPY 価格** | 7,399,276 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,320,000 円 / 7,570,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 606（監視ログ 25967 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 07:44 | ⚪ HOLD | 7,399,276 | 0.00 | 49,786.70 | 0.65 | [gemini-3.5-flash-lite] RSIが極度な売られ過ぎ水準(21.29)にあり、急落後の自律反発を期待してポジションを維持。 |
| 12/15 07:39 | ⚪ HOLD | 7,413,656 | 0.00 | 49,886.55 | 0.65 | [gemini-3.5-flash-lite] RSIが売られすぎ水準まで低下していますが下降トレンド継続中。下落後の小康状態を監視するため保有継続。 |
| 12/15 07:34 | 🟢 BUY | 7,410,102 | 59.91 | 49,847.51 | 0.65 | [合議 2/3 BUY (Hydrogen:HOLD, 3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] 15分足RSIが22.09と売られ過ぎ水準に達し、ボリンジャーバンド下限を下回る急落後のリバウンドを狙う逆張り買い。 |
| 12/15 07:34 | ⚪ HOLD | 7,437,896 | 0.00 | 49,928.05 | 0.79 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash:HOLD, 3.5-flash:HOLD)] 1時間足・15分足ともに強力な下落トレンドが続いており、ボリンジャーバンド下限を割り込む急落中で反転サインが見られないため見送ります。 |
| 12/15 07:30 | ⚪ HOLD | 7,494,864 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャーバンド下限近辺に位置。反発の可能性はあるが下落リスクを考慮して様子見。 |
| 12/15 07:26 | ⚪ HOLD | 7,498,301 | 0.00 | 49,928.05 | 0.85 | [gemini-3.6-flash] 1時間足・15分足ともに下降トレンド中で下落圧力が継続。底打ちの反発サインが未確認のため静観。 |
| 12/15 07:20 | ⚪ HOLD | 7,504,033 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドでRSIも低迷中。下値模索中のため様子見。 |
| 12/15 07:15 | ⚪ HOLD | 7,493,568 | 0.00 | 49,928.05 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャーバンド下限付近。様子見が賢明。 |
| 12/15 07:11 | ⚪ HOLD | 7,519,021 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱く、下値模索中のため様子見 |
| 12/15 07:06 | ⚪ HOLD | 7,518,225 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、MACDも下向きのため様子見。 |
| 12/15 07:01 | ⚪ HOLD | 7,514,155 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャーバンド下限付近に位置するが、明確な反転シグナルや勢いが不足しているため様子見する。 |
| 12/15 06:56 | ⚪ HOLD | 7,517,995 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャー下限付近に位置しており、明確な反転シグナルを確認するまで様子見する。 |
| 12/15 06:50 | ⚪ HOLD | 7,531,805 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドでMACD下落中。ボリンジャーバンド下限付近だが明確な反転シグナルを確認するまで様子見。 |
| 12/15 06:45 | ⚪ HOLD | 7,524,455 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱く、下値模索の可能性があるため様子見。 |
| 12/15 06:41 | ⚪ HOLD | 7,510,000 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドでRSIも低下中。下値支持線付近での推移だが、明確な反転シグナルを確認するまで様子見。 |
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
