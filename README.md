# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 14:59:44 JST` / 状態更新: `2026-12-15 14:56:15 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,408.33 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,591.67 円（-3.18%）** |
| **最新 BTC/JPY 価格** | 7,191,554 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,050,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 696（監視ログ 28152 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 14:56 | ⚪ HOLD | 7,196,526 | 0.00 | 48,445.69 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域ですが、下落トレンド継続中。ボリンジャー下限付近での踏み留まりを確認するためHOLD。 |
| 12/15 14:50 | ⚪ HOLD | 7,187,378 | 0.00 | 48,371.14 | 0.70 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(20付近)に達しており、ボリンジャー下限に接近。反発の余地があるため保有を継続する。 |
| 12/15 14:45 | ⚪ HOLD | 7,189,507 | 0.00 | 48,424.02 | 0.65 | [gemini-3.5-flash-lite] RSIが売られすぎ圏(21)に達しボリンジャー下限付近ですが、下落トレンド継続中のため一時保有で様子見します。 |
| 12/15 14:41 | ⚪ HOLD | 7,194,558 | 0.00 | 48,415.11 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域だが下落トレンドが強くボリンジャー下限に接触中。反発を期待してポジションを維持。 |
| 12/15 14:36 | ⚪ HOLD | 7,194,354 | 0.00 | 48,417.96 | 0.65 | [gemini-3.5-flash-lite] RSIが21.6と極度の売られすぎ状態。ボリンジャーバンド下限付近であり、さらなる下落リスクもあるが反発を期待してホールド。 |
| 12/15 14:31 | ⚪ HOLD | 7,209,084 | 0.00 | 48,503.63 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準(22)だが下降トレンド継続中。下限バンド付近で反発余地をみるため保有継続。 |
| 12/15 14:30 | ⚪ HOLD | 7,218,221 | 0.00 | 48,569.89 | 0.70 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準にあるが、上位足の下落トレンドとボリンジャーバンド下限付近での推移を考慮し、反発を待つため継続保有。 |
| 12/15 14:24 | ⚪ HOLD | 7,216,367 | 0.00 | 48,579.60 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ水準にあるが下落トレンド継続中。ボリンジャー下限付近で反発を期待しつつポジションを維持。 |
| 12/15 14:21 | ⚪ HOLD | 7,242,689 | 0.00 | 48,710.48 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準ですが下落トレンド継続中。含み損のためボリンジャー下限付近での踏み留まりを期待し保有継続。 |
| 12/15 14:16 | ⚪ HOLD | 7,248,133 | 0.00 | 48,778.12 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏にありボリンジャー下限付近で底固め中。下落トレンド継続中だが、反発を期待して保有継続。 |
| 12/15 14:12 | ⚪ HOLD | 7,245,187 | 0.00 | 48,760.76 | 0.75 | [gemini-3.6-flash] 15分・1時間足のRSIが24台と極度の売られすぎ。下値721万付近で下げ止まりの兆候がありSL未抵触のため、反発期待でHOLD。 |
| 12/15 14:06 | ⚪ HOLD | 7,243,621 | 0.00 | 48,744.66 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準にあるが下降トレンド継続中。ボリンジャー下限付近での踏みとどまりを監視し保有継続。 |
| 12/15 14:01 | ⚪ HOLD | 7,256,209 | 0.00 | 48,832.47 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏にありボリンジャー下限付近だが、上位足のダウントrends継続中なため一旦HOLD。 |
| 12/15 13:56 | ⚪ HOLD | 7,243,241 | 0.00 | 48,740.64 | 0.65 | [gemini-3.5-flash-lite] RSIが23.78と過売り圏だが下落トレンド継続中。現状はホールドして反発を待つ。 |
| 12/15 13:51 | ⚪ HOLD | 7,236,277 | 0.00 | 48,701.25 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域ですが、下落トレンド継続中でボリンジャー下限付近。パニック売りを避け保有継続します。 |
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
