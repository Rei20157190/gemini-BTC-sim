# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 16:15:08 JST` / 状態更新: `2026-12-15 16:14:52 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,310.39 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,689.61 円（-3.38%）** |
| **最新 BTC/JPY 価格** | 7,178,952 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 6,950,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 710（監視ログ 28492 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 16:14 | ⚪ HOLD | 7,175,696 | 0.00 | 48,285.96 | 0.60 | [gemini-3.5-flash-lite] 直近の下落から反発の兆しが見られるが上位足は依然ダウントレンドのためポジションを保持して様子見。 |
| 12/15 16:09 | ⚪ HOLD | 7,159,186 | 0.00 | 48,163.86 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 15分足で下髭を伴う反発が見られるが上位足は依然ダウントレンド。ポジションを保有継続して様子見する。 |
| 12/15 16:07 | ⚪ HOLD | 7,129,339 | 0.00 | 47,977.09 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域で底固め中。下位足での反発の兆しが見られるためポジションを維持する。 |
| 12/15 16:02 | ⚪ HOLD | 7,132,000 | 0.00 | 47,996.83 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIは売られ過ぎ領域で底固め中だが上位足は下降トレンド。一旦ポジションを維持して反発を待つ。 |
| 12/15 16:01 | ⚪ HOLD | 7,085,167 | 0.00 | 47,683.79 | 0.70 | [gemini-3.5-flash-lite] RSIは15以下と歴史的な売られすぎ水準にあり、ボリンジャー下限付近に位置するため一時的な反発を期待してポジションを保持します。 |
| 12/15 15:56 | ⚪ HOLD | 7,081,716 | 0.00 | 47,655.43 | 0.70 | [gemini-3.5-flash-lite] RSIは14.8と記録的な売られ過ぎ水準であり、ボリンジャー下限付近に位置するため、底打ちの反発を期待してポジションを維持します。 |
| 12/15 15:51 | ⚪ HOLD | 7,101,689 | 0.00 | 47,752.91 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準にあるが下落トレンド継続中。ボリンジャー下限付近のためパニック売りを避け保持。 |
| 12/15 15:46 | ⚪ HOLD | 7,098,722 | 0.00 | 47,759.91 | 0.70 | [gemini-3.5-flash-lite] RSIは極度の売られすぎ水準(15前後)にあり、ボリンジャー下限付近のため底打ち反発を期待してHOLDします。 |
| 12/15 15:26 | ⚪ HOLD | 7,151,742 | 0.00 | 48,122.54 | 0.65 | [gemini-3.5-flash-lite] RSIが19まで低下し売られ過ぎだがダウントレンド継続中。底固めを期待してポジションを継続する。 |
| 12/15 15:20 | ⚪ HOLD | 7,170,000 | 0.00 | 48,228.15 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(20.6)だが下落トレンド中であり、ボリンジャー下限付近のため一旦ホールドして様子見。 |
| 12/15 15:15 | ⚪ HOLD | 7,186,971 | 0.00 | 48,366.51 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準にあるが下落トレンド継続中。現状はホールドして反発を待つ。 |
| 12/15 15:11 | ⚪ HOLD | 7,175,151 | 0.00 | 48,286.21 | 0.65 | [gemini-3.5-flash-lite] RSIが売られすぎ圏（21）にあるものの下落トレンド継続中。現状はホールドして反発を待つ。 |
| 12/15 15:06 | ⚪ HOLD | 7,171,711 | 0.00 | 48,268.63 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準(21以下)にありボリンジャー下限付近だが、下落トレンド継続中のため一旦ホールドして様子見。 |
| 12/15 15:01 | ⚪ HOLD | 7,175,364 | 0.00 | 48,301.35 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(21)ですが下落トレンド継続中。一旦様子見のため保有維持。 |
| 12/15 14:56 | ⚪ HOLD | 7,196,526 | 0.00 | 48,445.69 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域ですが、下落トレンド継続中。ボリンジャー下限付近での踏み留まりを確認するためHOLD。 |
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
