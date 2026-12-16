# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 17:15:00 JST` / 状態更新: `2026-12-16 17:11:24 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,528.85 円** |
| **損益（初期 50,000 円比）** | 📉 **-471.15 円（-0.94%）** |
| **最新 BTC/JPY 価格** | 7,202,355 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,100,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 1008（監視ログ 35987 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 17:11 | ⚪ HOLD | 7,208,920 | 0.00 | 49,565.50 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンドだが直近で反発の動きがあり、現在微小な含み損のため様子見を継続する。 |
| 12/16 17:06 | ⚪ HOLD | 7,210,001 | 0.00 | 49,593.70 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが直近反発が見られ、含み損小幅のため保有を継続する。 |
| 12/16 17:01 | ⚪ HOLD | 7,223,933 | 0.00 | 49,684.42 | 0.65 | [gemini-3.5-flash-lite] 下落後の反発局面。1時間足はダウントレンドだが足元で下げ渋っており、利益圏への回復を待ちHOLD。 |
| 12/16 16:56 | ⚪ HOLD | 7,229,597 | 0.00 | 49,721.24 | 0.65 | [gemini-3.5-flash-lite] 下値から小幅に反発中。上位足はダウントレンドだが、直近の戻りを評価しつつ様子見を継続。 |
| 12/16 16:51 | ⚪ HOLD | 7,211,272 | 0.00 | 49,588.52 | 0.60 | [gemini-3.5-flash-lite] 下落トレンド中ですが、直近で反発の動きがあり含み損も許容範囲内。様子見のためポジションを維持します。 |
| 12/16 16:46 | ⚪ HOLD | 7,216,214 | 0.00 | 49,604.10 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが直近反発の兆しがあり、含み損中のためホールドして様子を見る。 |
| 12/16 16:27 | ⚪ HOLD | 7,167,520 | 0.00 | 49,319.06 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で反発の兆し。RSIも低く推移しているため、下落一服を待ちホールド。 |
| 12/16 16:22 | ⚪ HOLD | 7,180,330 | 0.00 | 49,372.87 | 0.64 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド下限付近で反発の兆し。RSIも売られ過ぎ圏にあり、下落一服後の自律反発を期待して保有継続。 |
| 12/16 16:21 | ⚪ HOLD | 7,144,926 | 0.00 | 49,117.35 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(30.8)にあり、下位足の下落一服を観察中。ポジションは保持して反発を待つ。 |
| 12/16 16:15 | ⚪ HOLD | 7,134,457 | 0.00 | 49,056.23 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域だが下落トレンド継続中。底固めを待つため一旦ホールド。 |
| 12/16 16:13 | ⚪ HOLD | 7,139,074 | 0.00 | 49,105.83 | 0.65 | [gemini-3.5-flash-lite] 15分足RSIが29.17と売られ過ぎ圏だが下落トレンド継続中。一旦様子見して反発を待つ。 |
| 12/16 16:08 | ⚪ HOLD | 7,142,280 | 0.00 | 49,107.75 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが、下落トレンド継続中。底固めを待ちます。 |
| 12/16 16:03 | ⚪ HOLD | 7,160,000 | 0.00 | 49,252.46 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ圏に突入し、ボリンジャー下限付近で推移。下落トレンド中だが、自律反発を期待し保有継続。 |
| 12/16 16:01 | ⚪ HOLD | 7,194,921 | 0.00 | 49,456.13 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。RSI低下も下値支持帯に接近しているため、ポジションを保持し反発を待つ。 |
| 12/16 15:56 | ⚪ HOLD | 7,185,001 | 0.00 | 49,421.74 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近での推移。売られ過ぎだがダウントレンド継続中のためHOLDで様子見。 |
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
