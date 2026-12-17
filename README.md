# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 15:45:16 JST` / 状態更新: `2026-12-17 15:41:37 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,245.75 円** |
| **損益（初期 50,000 円比）** | 📉 **-754.25 円（-1.51%）** |
| **最新 BTC/JPY 価格** | 7,319,899 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672695 BTC |
| **平均取得単価** | 7,323,867 円 |
| **損切り / 利確ライン** | 7,215,000 円 / 7,440,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 7 / 6 / 1285（監視ログ 43002 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 15:41 | ⚪ HOLD | 7,325,487 | 0.00 | 49,259.24 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、直近ローソク足もボリンジャーバンド上限近辺で推移しているため、追加の利益を狙い保有を継続。 |
| 12/17 15:36 | ⚪ HOLD | 7,316,541 | 0.00 | 49,218.00 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でRSIも健全。ボリンジャーバンド上部付近での推移を確認しつつポジションを継続保有します。 |
| 12/17 15:31 | ⚪ HOLD | 7,300,066 | 0.00 | 49,125.41 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド維持。価格はボリンジャーバンド中央付近で推移しており、現在の含み損を耐えつつ様子見する。 |
| 12/17 15:26 | ⚪ HOLD | 7,309,634 | 0.00 | 49,152.62 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド中央付近で揉み合っているが、トレンド継続を期待してホールド。 |
| 12/17 15:21 | ⚪ HOLD | 7,300,820 | 0.00 | 49,106.74 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、軽微な含み損はあるが保合い内での推移のためポジションを維持する。 |
| 12/17 15:15 | ⚪ HOLD | 7,307,737 | 0.00 | 49,148.42 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、小幅な調整中のためポジションを継続保有。 |
| 12/17 15:11 | ⚪ HOLD | 7,308,164 | 0.00 | 49,170.60 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。MACDヒストグラムの縮小に注意しつつ、現ポジションはホールドして様子を見る。 |
| 12/17 15:06 | ⚪ HOLD | 7,307,550 | 0.00 | 49,116.18 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド中央付近で推移しており、ホールドして様子を見る。 |
| 12/17 15:01 | ⚪ HOLD | 7,298,286 | 0.00 | 49,080.78 | 0.65 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドを維持しており、ボリンジャーバンド中央付近で推移。小幅な押し目であり現状はホールド。 |
| 12/17 14:56 | ⚪ HOLD | 7,305,180 | 0.00 | 49,139.84 | 0.65 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でRSIも安定。ポジション保有中でさらなる上値を狙うためホールド。 |
| 12/17 14:50 | ⚪ HOLD | 7,295,811 | 0.00 | 49,059.65 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド維持。MACDヒストグラム調整中だが、大きな崩れはなく保有継続。 |
| 12/17 14:45 | ⚪ HOLD | 7,302,500 | 0.00 | 49,110.65 | 0.65 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続中でRSIも安定しているため、ポジションを維持して様子見する。 |
| 12/17 14:41 | ⚪ HOLD | 7,311,949 | 0.00 | 49,225.42 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド内に収まっており、保有継続。 |
| 12/17 14:36 | ⚪ HOLD | 7,308,975 | 0.00 | 49,148.37 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でRSIも堅調。含み損は軽微であり、現行の損切ラインと利確ラインを維持してホールドする。 |
| 12/17 14:31 | ⚪ HOLD | 7,315,556 | 0.00 | 49,175.40 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、移動平均線やボリンジャーバンドの推移も健全なため現在のポジションを継続します。 |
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
