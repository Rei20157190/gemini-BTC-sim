# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 12:30:35 JST` / 状態更新: `2026-12-15 12:26:56 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,347.93 円** |
| **損益（初期 50,000 円比）** | 📉 **-652.07 円（-1.30%）** |
| **最新 BTC/JPY 価格** | 7,333,204 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,250,000 円 / 7,550,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 668（監視ログ 27390 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 12:26 | ⚪ HOLD | 7,355,000 | 0.00 | 49,497.31 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中だが、RSIやMACDヒストグラムに底打ちの兆候が見られるためポジションを維持する。 |
| 12/15 12:21 | ⚪ HOLD | 7,345,369 | 0.00 | 49,430.63 | 0.60 | [gemini-3.5-flash-lite] ボリンジャー下限付近でRSIが売られすぎ圏。上位足は下落トレンドだが、底固めを期待して現状はポジションを維持。 |
| 12/15 12:16 | ⚪ HOLD | 7,346,493 | 0.00 | 49,430.01 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近でRSIが低下もMACDヒストグラムは改善傾向。下落トレンド中だが一旦様子見して保有継続。 |
| 12/15 11:44 | ⚪ HOLD | 7,357,460 | 0.00 | 49,513.87 | 0.55 | [gemini-3.5-flash-lite] 1時間足下落トレンドだがRSIが売られ過ぎ圏にあり、下値模索中。現状はホールドして様子を見る。 |
| 12/15 11:39 | ⚪ HOLD | 7,361,599 | 0.00 | 49,536.75 | 0.65 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足ともにRSI30台前半で売られすぎ水準に近く、15分足MACDヒストグラムもプラス転換。損切りライン(725万円)未到達のため反発を待ちHOLD。 |
| 12/15 11:36 | ⚪ HOLD | 7,389,615 | 0.00 | 49,716.73 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続だがMACDヒストグラムが改善中。含み損は軽微であり現状はポジションを維持する。 |
| 12/15 11:30 | ⚪ HOLD | 7,396,961 | 0.00 | 49,779.69 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、15分足で下値から反発の兆しがあり、含み損小幅のためホールドして様子を見る。 |
| 12/15 11:26 | ⚪ HOLD | 7,384,022 | 0.00 | 49,705.93 | 0.65 | [gemini-3.5-flash-lite] 下位足でMACDがヒストグラム改善を見せつつも上位足はダウントレンド継続。現状は様子見を継続する。 |
| 12/15 11:20 | ⚪ HOLD | 7,379,445 | 0.00 | 49,624.77 | 0.64 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1h足はダウントレンドだがRSIは売られ過ぎ水準。下値固め中でありポジションをホールドして様子を見る。 |
| 12/15 11:20 | ⚪ HOLD | 7,416,778 | 0.00 | 49,605.73 | 0.65 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash:HOLD, 3.5-flash-lite:HOLD)] 直近足で高出来高を伴う陽線が出現しMACDヒストグラムが改善。ほぼ建値水準のためTP755万円目標で保持。 |
| 12/15 11:20 | ⚪ HOLD | 7,365,567 | 0.00 | 49,594.66 | 0.64 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIは売られ過ぎ圏に接近しているが、上位足の下降トレンド継続中で、様子見のためポジションを維持する。 |
| 12/15 11:19 | ⚪ HOLD | 7,400,759 | 0.00 | 49,572.10 | 0.64 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレンド継続中だが、短期的には下値から持ち直しの動きが見られるため、現ポジションを継続。 |
| 12/15 11:15 | ⚪ HOLD | 7,371,900 | 0.00 | 49,616.83 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続もRSIが売られ過ぎ領域に接近中。含み損はあるが下値支持線を意識しホールド。 |
| 12/15 11:14 | ⚪ HOLD | 7,371,899 | 0.00 | 49,611.04 | 0.61 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 1時間足は下降トレンドだが両時間足ともRSIが31台と売られ過ぎ圏に接近。15分足MACDヒストグラムもプラスで725万円の損切りライン未到達のため反発を待ちHOLD。 |
| 12/15 11:11 | ⚪ HOLD | 7,403,116 | 0.00 | 49,725.46 | 0.55 | [gemini-3.5-flash-lite] 上位足は下降トレンドだがMACDヒストグラムが改善傾向。含み損縮小を期待し現状維持。 |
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
