# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 17:59:47 JST` / 状態更新: `2026-12-16 17:56:09 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,380.37 円** |
| **損益（初期 50,000 円比）** | 📉 **-619.63 円（-1.24%）** |
| **最新 BTC/JPY 価格** | 7,180,616 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,100,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 1017（監視ログ 36242 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 17:56 | ⚪ HOLD | 7,190,000 | 0.00 | 49,469.42 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続だが、現在保有中で含み損は小さく、下値サポート近辺のためホールドして様子を見る。 |
| 12/16 17:50 | ⚪ HOLD | 7,203,867 | 0.00 | 49,521.18 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中だが下値模索から一旦小康状態。含み損中だがボリンジャーバンド中央付近で推移しており様子見。 |
| 12/16 17:45 | ⚪ HOLD | 7,206,024 | 0.00 | 49,575.77 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが、直近の安値圏からの反発とRSI回復を受け、ポジションを維持して様子見する。 |
| 12/16 17:41 | ⚪ HOLD | 7,201,960 | 0.00 | 49,505.85 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドだがボリンジャー下限付近から反発後もみ合い中。含み損許容範囲内で様子見。 |
| 12/16 17:36 | ⚪ HOLD | 7,220,662 | 0.00 | 49,642.66 | 0.65 | [gemini-3.5-flash-lite] 下落トレンド中ですが急落後の反発局面でボリンジャーバンド中央付近に推移。様子見を継続します。 |
| 12/16 17:30 | ⚪ HOLD | 7,219,826 | 0.00 | 49,661.28 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、直近はボリンジャー中央付近で小康状態。ホールドして様子を見る。 |
| 12/16 17:26 | ⚪ HOLD | 7,219,825 | 0.00 | 49,661.28 | 0.60 | [gemini-3.5-flash-lite] 15分足で底固めの動きが見られるが上値も重いため、現状はポジションを保持して様子を見る。 |
| 12/16 17:21 | ⚪ HOLD | 7,211,706 | 0.00 | 49,621.44 | 0.60 | [gemini-3.5-flash-lite] 15分足で底固めから反発傾向にあり、上位足の下降トレンドは残るが保有継続して様子見する。 |
| 12/16 17:15 | ⚪ HOLD | 7,197,983 | 0.00 | 49,507.94 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが、直近は持ち直しの動き。現在の含み損を抱えつつも、保ち合い継続のためホールド。 |
| 12/16 17:11 | ⚪ HOLD | 7,208,920 | 0.00 | 49,565.50 | 0.60 | [gemini-3.5-flash-lite] 1時間足は下降トレンドだが直近で反発の動きがあり、現在微小な含み損のため様子見を継続する。 |
| 12/16 17:06 | ⚪ HOLD | 7,210,001 | 0.00 | 49,593.70 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが直近反発が見られ、含み損小幅のため保有を継続する。 |
| 12/16 17:01 | ⚪ HOLD | 7,223,933 | 0.00 | 49,684.42 | 0.65 | [gemini-3.5-flash-lite] 下落後の反発局面。1時間足はダウントレンドだが足元で下げ渋っており、利益圏への回復を待ちHOLD。 |
| 12/16 16:56 | ⚪ HOLD | 7,229,597 | 0.00 | 49,721.24 | 0.65 | [gemini-3.5-flash-lite] 下値から小幅に反発中。上位足はダウントレンドだが、直近の戻りを評価しつつ様子見を継続。 |
| 12/16 16:51 | ⚪ HOLD | 7,211,272 | 0.00 | 49,588.52 | 0.60 | [gemini-3.5-flash-lite] 下落トレンド中ですが、直近で反発の動きがあり含み損も許容範囲内。様子見のためポジションを維持します。 |
| 12/16 16:46 | ⚪ HOLD | 7,216,214 | 0.00 | 49,604.10 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが直近反発の兆しがあり、含み損中のためホールドして様子を見る。 |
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
