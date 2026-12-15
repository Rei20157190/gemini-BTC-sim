# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 01:59:45 JST` / 状態更新: `2026-12-16 01:58:29 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,044.55 円** |
| **損益（初期 50,000 円比）** | 📈 **+44.55 円（+0.09%）** |
| **最新 BTC/JPY 価格** | 7,284,209 円 |
| **現金残高（JPY）** | 50,044.55 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 4 / 4 / 812（監視ログ 30925 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 01:58 | ⚪ HOLD | 7,296,446 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] MACDヒストグラムが弱含んでおり、方向感が不明瞭なため様子見。 |
| 12/16 01:53 | ⚪ HOLD | 7,291,847 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] MACDヒストグラムが負で上値の重さが意識されるため、明確な反発シグナルが出るまで様子見。 |
| 12/16 01:48 | ⚪ HOLD | 7,277,339 | 0.00 | 50,044.55 | 0.70 | [gemini-3.5-flash] 15分足MACDの負のヒストグラム拡大と20SMA割れにより下落圧力が継続中。明確な底打ちシグナルが出るまで観望。 |
| 12/16 01:42 | ⚪ HOLD | 7,271,087 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDは下落モメンタム継続中だが、ボリンジャー下限付近で推移しており明確な反転シグナルを確認するため様子見。 |
| 12/16 01:37 | ⚪ HOLD | 7,285,575 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDヒストグラムが負で下落圧力が残るため、様子見を継続。 |
| 12/16 01:31 | ⚪ HOLD | 7,265,915 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDは下向きでボリンジャーバンド下限付近だが、上位足は上昇トレンドのため様子見。 |
| 12/16 01:29 | ⚪ HOLD | 7,272,221 | 0.00 | 50,044.55 | 0.50 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] ボリンジャーバンド下限付近で推移し底固め中だが、モメンタムが弱いため様子見とする。 |
| 12/16 01:25 | ⚪ HOLD | 7,300,001 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] 1h足の上昇トレンド継続を確認中ですが、出来高が非常に薄くMACDヒストグラムが弱いため様子見します。 |
| 12/16 01:20 | ⚪ HOLD | 7,298,626 | 0.00 | 50,044.55 | 0.50 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] MACDヒストグラムが弱くボラティリティとモメンタムが不十分なため、ポジションなしで様子見。 |
| 12/16 01:17 | ⚪ HOLD | 7,271,333 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACD下落中で方向感が不明確なため、様子見します。 |
| 12/16 01:12 | ⚪ HOLD | 7,281,203 | 0.00 | 50,044.55 | 0.00 | [gemini-3.5-flash-lite] 資金不足により取引を実行できないため、様子見とします。 |
| 12/16 01:07 | ⚪ HOLD | 7,291,097 | 0.00 | 50,044.55 | 0.53 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足のトレンドは上向きですがMACDが弱含みであり、ボラティリティとコストを考慮して様子見します。 |
| 12/16 01:03 | ⚪ HOLD | 7,264,458 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 下落トレンドが継続中であり、直近のボラティリティやMACDの弱さを考慮して様子見とします。 |
| 12/16 00:59 | ⚪ HOLD | 7,290,090 | 0.00 | 50,044.55 | 0.50 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] ボリンジャーバンド下限付近で推移し下落モメンタムが継続中のため、様子見。 |
| 12/16 00:56 | ⚪ HOLD | 7,318,289 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 15分足で小反発しているが、MACDやボリンジャーバンドの状況から様子見が妥当。 |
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
