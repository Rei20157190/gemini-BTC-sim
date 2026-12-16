# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 14:59:54 JST` / 状態更新: `2026-12-16 14:56:14 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,870.09 円** |
| **損益（初期 50,000 円比）** | 📉 **-129.91 円（-0.26%）** |
| **最新 BTC/JPY 価格** | 7,250,183 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,180,000 円 / 7,380,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 982（監視ログ 35310 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 14:56 | ⚪ HOLD | 7,260,771 | 0.00 | 49,938.78 | 0.60 | [gemini-3.5-flash-lite] MACDはプラス圏ですが直近足で下落圧力が強まっており、下位足調整中のため現ポジションを保有して様子見します。 |
| 12/16 14:51 | ⚪ HOLD | 7,259,489 | 0.00 | 49,934.10 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド中央付近で推移。トレンドの方向感に注意しつつポジションを維持します。 |
| 12/16 14:45 | ⚪ HOLD | 7,279,077 | 0.00 | 50,041.75 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムがプラス圏を維持しており、ボリンジャーバンド中央付近で推移中。現状ポジションをホールド。 |
| 12/16 14:41 | ⚪ HOLD | 7,288,785 | 0.00 | 50,139.57 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムはプラス圏ですがボリンジャーバンドの上限に近づいており、上位足がダウントレントのため様子見します。 |
| 12/16 14:36 | ⚪ HOLD | 7,276,309 | 0.00 | 50,061.95 | 0.65 | [gemini-3.5-flash-lite] 上値が重くなりつつあるがボリンジャーバンド中央付近で推移中。現状のポジションを維持して様子見。 |
| 12/16 14:31 | ⚪ HOLD | 7,293,022 | 0.00 | 50,140.65 | 0.65 | [gemini-3.5-flash-lite] MACDは強気、RSIも中立でボリンジャーバンド上限近辺。上位足は下落トレンドだが15分足の押し目維持でホールド。 |
| 12/16 14:26 | ⚪ HOLD | 7,300,692 | 0.00 | 50,221.49 | 0.65 | [gemini-3.5-flash-lite] MACDは強気だが上位足はダウントレンド中。ボリンジャー上限付近で利益を保持しつつ様子見。 |
| 12/16 14:21 | ⚪ HOLD | 7,295,884 | 0.00 | 50,184.45 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移。MACDも強気のため利益を伸ばす方針でホールドする。 |
| 12/16 14:15 | ⚪ HOLD | 7,294,199 | 0.00 | 50,172.85 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限近くで推移しており、上位足のトレンドに注意しながら利確目標に向けホールド。 |
| 12/16 14:12 | ⚪ HOLD | 7,307,898 | 0.00 | 50,223.58 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺で推移しMACDも強いため、利益を伸ばすためポジションを維持します。 |
| 12/16 14:07 | ⚪ HOLD | 7,316,864 | 0.00 | 50,318.14 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に近づくもMACDは好転中で含み益。トレンド継続を見極めホールド。 |
| 12/16 14:02 | ⚪ HOLD | 7,324,899 | 0.00 | 50,362.04 | 0.65 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド上限に到達し短期モメンタムが強い一方、1時間足はダウントレンド中のためHOLDして様子見。 |
| 12/16 14:01 | ⚪ HOLD | 7,298,379 | 0.00 | 50,183.61 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムが強く上昇中でボリンジャーバンド上限近辺。トレンド継続を見込みポジションを維持。 |
| 12/16 13:56 | ⚪ HOLD | 7,291,876 | 0.00 | 50,156.87 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限に接近しつつもMACDヒストグラムが強く、利益圏内を維持しているためホールドします。 |
| 12/16 13:50 | ⚪ HOLD | 7,290,415 | 0.00 | 50,126.06 | 0.70 | [gemini-3.5-flash-lite] MACDヒストグラムが拡大中でボリンジャーバンド上方に位置。トレンド監視しつつポジション維持。 |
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
