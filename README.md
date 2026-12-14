# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 19:15:18 JST` / 状態更新: `2026-12-14 19:11:40 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,598,520 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 452（監視ログ 21857 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 19:11 | ⚪ HOLD | 7,603,121 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱気。ボリンジャー下限付近だが明確な反転シグナルがないため様子見。 |
| 12/14 19:06 | ⚪ HOLD | 7,595,881 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でRSIも低いため、ボリンジャー下限付近での様子見を優先します。 |
| 12/14 19:01 | ⚪ HOLD | 7,594,046 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中であり、下位足もボリンジャーバンド下限付近で方向感が乏しいため様子見。 |
| 12/14 18:59 | ⚪ HOLD | 7,584,825 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でボリンジャーバンド下限付近に位置するが、明確な反転シグナルや底打ちが確認できないため様子見。 |
| 12/14 18:53 | ⚪ HOLD | 7,587,831 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 下落トレンド中でボリンジャーバンド下限付近に位置するが、明確な反転シグナルを確認するまで様子見。 |
| 12/14 18:48 | ⚪ HOLD | 7,584,510 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドでRSIも低迷中。ボリンジャーバンド下限付近だが下落圧力が強く様子見。 |
| 12/14 18:26 | ⚪ HOLD | 7,608,600 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送ります。 |
| 12/14 18:20 | ⚪ HOLD | 7,623,888 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足が下降トレンドであり、買い条件を満たさないため様子見。 |
| 12/14 18:15 | ⚪ HOLD | 7,613,120 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がダウントレンドのため買いは見送り、現金保有を維持します。 |
| 12/14 18:11 | ⚪ HOLD | 7,595,718 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がダウントレント中のため、ルールに従いキャッシュ保有で新規買いは見送り様子見します。 |
| 12/14 18:06 | ⚪ HOLD | 7,586,796 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足がDOWNTRENDであり、ルールに従い現金保有時は買いを見送り待機します。 |
| 12/14 18:01 | ⚪ HOLD | 7,604,570 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足トレンドがDOWNTRENDであり、ルール上買い注文不可。現金保有のまま様子見。 |
| 12/14 17:56 | ⚪ HOLD | 7,607,988 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 上位足がダウントトレンドかつ15分足のMACDヒストグラムがマイナスであり、新規買いの条件を満たさないため見送り。 |
| 12/14 17:50 | ⚪ HOLD | 7,609,319 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足がダウントレンド中でキャッシュ保有のため、新規の買いは見送り様子見。 |
| 12/14 17:45 | ⚪ HOLD | 7,603,056 | 0.00 | 49,928.05 | 0.90 | [gemini-3.5-flash-lite] 1時間足が下降トレンド中でキャッシュ保有中のため新規買いは見送り、様子見とします。 |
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
