# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 16:44:52 JST` / 状態更新: `2026-12-17 16:41:50 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,364.18 円** |
| **損益（初期 50,000 円比）** | 📉 **-635.82 円（-1.27%）** |
| **最新 BTC/JPY 価格** | 7,338,014 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672695 BTC |
| **平均取得単価** | 7,323,867 円 |
| **損切り / 利確ライン** | 7,240,000 円 / 7,440,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 7 / 6 / 1297（監視ログ 43334 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 16:41 | ⚪ HOLD | 7,335,944 | 0.00 | 49,332.20 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でボリンジャーバンドの上限付近に位置しています。利益を伸ばすために保有を継続します。 |
| 12/17 16:36 | ⚪ HOLD | 7,330,416 | 0.00 | 49,299.33 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しボリンジャーバンド上部付近に位置。現状はホールドしてさらなる上昇を期待。 |
| 12/17 16:31 | ⚪ HOLD | 7,327,292 | 0.00 | 49,293.99 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド上限付近で推移しており、ホールドして利を伸ばす方針。 |
| 12/17 16:27 | ⚪ HOLD | 7,339,100 | 0.00 | 49,392.27 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でボリンジャーバンド上限近辺に位置。利益を伸ばすため保有を継続。 |
| 12/17 16:21 | ⚪ HOLD | 7,327,146 | 0.00 | 49,289.34 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でRSIも堅調。BB上限手前だがホールドして様子を見る。 |
| 12/17 16:16 | ⚪ HOLD | 7,318,386 | 0.00 | 49,230.41 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドを継続中で、価格はSMA20とボリンジャーバンドの上位に位置しているためポジションを保持。 |
| 12/17 16:11 | ⚪ HOLD | 7,318,107 | 0.00 | 49,225.11 | 0.75 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを継続中。RSIも堅調であり、現在のポジションを維持して様子見する。 |
| 12/17 16:06 | ⚪ HOLD | 7,319,601 | 0.00 | 49,231.83 | 0.65 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でボリンジャー上限付近。含み損わずかで様子見継続。 |
| 12/17 16:01 | ⚪ HOLD | 7,314,633 | 0.00 | 49,196.95 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド中央・SMAも上向きでホールド継続が妥当。 |
| 12/17 15:56 | ⚪ HOLD | 7,326,203 | 0.00 | 49,286.20 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でボリンジャー上限付近。利益を伸ばすためホールド。 |
| 12/17 15:51 | ⚪ HOLD | 7,333,999 | 0.00 | 49,312.79 | 0.75 | [gemini-3.5-flash-lite] 上位足は上昇トレンド継続中でボリンジャー上限付近に位置。利益を伸ばすためホールド。 |
| 12/17 15:45 | ⚪ HOLD | 7,330,000 | 0.00 | 49,319.97 | 0.70 | [gemini-3.5-flash-lite] 1時間足の上昇トレンドとRSI・ボリンジャーバンドの上限接近を考慮し、利益を伸ばすために現状維持。 |
| 12/17 15:41 | ⚪ HOLD | 7,325,487 | 0.00 | 49,259.24 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、直近ローソク足もボリンジャーバンド上限近辺で推移しているため、追加の利益を狙い保有を継続。 |
| 12/17 15:36 | ⚪ HOLD | 7,316,541 | 0.00 | 49,218.00 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でRSIも健全。ボリンジャーバンド上部付近での推移を確認しつつポジションを継続保有します。 |
| 12/17 15:31 | ⚪ HOLD | 7,300,066 | 0.00 | 49,125.41 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド維持。価格はボリンジャーバンド中央付近で推移しており、現在の含み損を耐えつつ様子見する。 |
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
