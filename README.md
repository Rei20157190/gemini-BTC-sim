# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 10:44:54 JST` / 状態更新: `2026-12-16 10:41:29 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,511.68 円** |
| **損益（初期 50,000 円比）** | 📉 **-488.32 円（-0.98%）** |
| **最新 BTC/JPY 価格** | 7,198,077 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,050,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 928（監視ログ 33875 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 10:41 | ⚪ HOLD | 7,189,113 | 0.00 | 49,456.17 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレンド継続中だが、RSIやボリンジャーバンドから底固めを模索中。含み損のため保有継続。 |
| 12/16 10:38 | ⚪ HOLD | 7,218,285 | 0.00 | 49,608.13 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが足元で小幅に反発中。含み損はあるが構造を維持しているため継続保有。 |
| 12/16 10:33 | ⚪ HOLD | 7,220,687 | 0.00 | 49,641.63 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は下降トレンド継続中だが直近で小幅な反発が見られ、含み損中のため保有を継続して様子見。 |
| 12/16 10:30 | ⚪ HOLD | 7,193,837 | 0.00 | 49,473.89 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中だが、RSIやボリンジャーバンドから目立った売られすぎや急変は見られずポジションを維持。 |
| 12/16 10:25 | ⚪ HOLD | 7,201,613 | 0.00 | 49,536.01 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレント継続だが、直近は小幅な反発の兆しもあり、含み損小幅のため現ポジションを継続保有。 |
| 12/16 10:21 | ⚪ HOLD | 7,227,207 | 0.00 | 49,694.38 | 0.60 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレンドだが直近は底堅く推移。含み損縮小の余地を見るため現状維持。 |
| 12/16 10:20 | ⚪ HOLD | 7,193,710 | 0.00 | 49,502.89 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続だが、足元の売り圧力はやや一服。含み損を抱えつつも現状は様子見を継続する。 |
| 12/16 10:15 | ⚪ HOLD | 7,192,299 | 0.00 | 49,540.71 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドですがRSIは売られ過ぎ圏から持ち直しており、現ポジションを継続して様子見します。 |
| 12/16 10:11 | ⚪ HOLD | 7,197,012 | 0.00 | 49,503.49 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は下降トレンド継続だが下値模索から短期で小反発中。ポジションを維持して様子見する。 |
| 12/16 10:08 | ⚪ HOLD | 7,171,879 | 0.00 | 49,315.58 | 0.65 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足下落トレンド継続もボリンジャー下限付近で反発を模索中。含み損だが現行ポジションを維持。 |
| 12/16 10:06 | ⚪ HOLD | 7,199,726 | 0.00 | 49,489.97 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが短期的底固め中。損失が小さく様子見を継続する。 |
| 12/16 10:01 | ⚪ HOLD | 7,182,324 | 0.00 | 49,384.77 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが、ボリンジャー下限付近から自律反発の兆しもあり、含み損中のためホールド。 |
| 12/16 09:58 | ⚪ HOLD | 7,180,376 | 0.00 | 49,348.82 | 0.65 | [gemini-3.5-flash-lite] 1時間足は下降トレンド継続中ですが、直近の下値支持から反発の兆しもあり、一旦保有継続して様子を見ます。 |
| 12/16 09:53 | ⚪ HOLD | 7,178,117 | 0.00 | 49,368.15 | 0.65 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが、ボリンジャー下限付近から反発を試みており現状はポジションを保持して様子見する。 |
| 12/16 09:48 | ⚪ HOLD | 7,189,387 | 0.00 | 49,477.73 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足はダウントレンドだが15分足の反発・下値模索中。含み損はあるが現状は様子見を継続する。 |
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
