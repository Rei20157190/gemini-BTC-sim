# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 23:45:10 JST` / 状態更新: `2026-12-15 23:45:07 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,182.26 円** |
| **損益（初期 50,000 円比）** | 📈 **+182.26 円（+0.36%）** |
| **最新 BTC/JPY 価格** | 7,308,819 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00686537 BTC |
| **平均取得単価** | 7,281,059 円 |
| **損切り / 利確ライン** | 7,175,000 円 / 7,450,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 4 / 3 / 782（監視ログ 30337 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 23:44 | ⚪ HOLD | 7,290,629 | 0.00 | 50,102.41 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限近くまで急落も、1時間足トレンドは上昇中で、下値模索から反発の余地を見てポジションを維持。 |
| 12/15 23:39 | 🟢 BUY | 7,272,322 | 59.98 | 49,913.90 | 0.65 | [合議 2/2 BUY (3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] ボリンジャーバンド下限付近まで急落しRSIも売られ過ぎ水準のため、短期的反発を狙って打診買い。 |
| 12/15 23:34 | ⚪ HOLD | 7,277,712 | 0.00 | 49,987.16 | 0.55 | [合議 2/3 HOLD (3.5-flash-lite:BUY, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落トレンドが急激に進みボリンジャーバンド下限付近に到達しているが、底打ちの確認が未だ不十分なため様子見。 |
| 12/15 23:32 | ⚪ HOLD | 7,304,812 | 0.00 | 49,987.16 | 0.52 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇基調だが、15分足で直近急落中。MACD悪化や弱気ニュースもあり、下限(726万円付近)での下げ止まり確認まで待機。 |
| 12/15 23:31 | ⚪ HOLD | 7,333,333 | 0.00 | 49,987.16 | 0.50 | [gemini-3.5-flash-lite] 急落後のモメンタム低下とボラティリティ拡大を考慮し、様子見。 |
| 12/15 23:26 | ⚪ HOLD | 7,324,955 | 0.00 | 49,987.16 | 0.50 | [gemini-3.5-flash-lite] 急落直後で下値模索中のため、様子見（HOLD）とします。 |
| 12/15 23:21 | ⚪ HOLD | 7,323,936 | 0.00 | 49,987.16 | 0.66 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇傾向だが、15分足で急落が発生しMACDも陰転中。反発の兆候が確認できるまで静観。 |
| 12/15 23:16 | ⚪ HOLD | 7,360,226 | 0.00 | 49,987.16 | 0.50 | [gemini-3.5-flash-lite] 急落後の小幅反発局面で、MACDデッドクロス継続中のため様子見。方向感が定まるまで待機する。 |
| 12/15 22:56 | ⚪ HOLD | 7,438,992 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが72超えと買われすぎ水準にあり、直近のモメンタムが鈍化しているため、新規の買いは見送り様子見。 |
| 12/15 22:50 | ⚪ HOLD | 7,435,308 | 0.00 | 49,987.16 | 0.50 | [gemini-3.5-flash-lite] RSIが72.3と買われ過ぎ水準にあり、ボリンジャーバンドの上限に近づいているため新規買いは見送り様子見。 |
| 12/15 22:45 | ⚪ HOLD | 7,433,066 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが71.9と買われすぎ水準にあり、短期的モメンタムの天井感を確認するため様子見。 |
| 12/15 22:41 | ⚪ HOLD | 7,423,453 | 0.00 | 49,987.16 | 0.50 | [gemini-3.5-flash-lite] RSIが高水準に達しておりボリンジャーバンド上限付近のため、新規買いは見送り様子見。 |
| 12/15 22:35 | ⚪ HOLD | 7,425,374 | 0.00 | 49,987.16 | 0.55 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが70を超えて買われ過ぎ水準にあり、直近の急騰後のモメンタム一服を様子見する。 |
| 12/15 22:31 | ⚪ HOLD | 7,398,327 | 0.00 | 49,987.16 | 0.65 | [gemini-3.5-flash] 1時間足は横ばいで15分足も急伸後に反落中。ボリンジャーバンド高値圏のため押し目を待ち静観。 |
| 12/15 22:26 | ⚪ HOLD | 7,420,004 | 0.00 | 49,987.16 | 0.60 | [gemini-3.5-flash-lite] RSIが69.11と買われ過ぎ水準に近く、直近ローソク足で小幅下落しているため一旦様子見。 |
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
