# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 20:15:11 JST` / 状態更新: `2026-12-16 20:15:09 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,617.59 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,382.41 円（-2.76%）** |
| **最新 BTC/JPY 価格** | 7,103,909 円 |
| **現金残高（JPY）** | 48,617.59 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 5 / 5 / 1042（監視ログ 36833 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 20:15 | ⚪ HOLD | 7,103,909 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でMACDも弱含み。下値模索の局面であり、明確な反転シグナルを確認するまで様子見。 |
| 12/16 20:10 | ⚪ HOLD | 7,114,138 | 0.00 | 48,617.59 | 0.75 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, 3.5-flash:HOLD)] 1時間足・15分足ともに下落トレンドが継続しており出来高も乏しいため見送りが妥当。 |
| 12/16 20:05 | ⚪ HOLD | 7,086,801 | 0.00 | 48,617.59 | 0.85 | [gemini-3.6-flash] 1時間足・15分足ともに下降トレンドが継続中であり、RSI低水準ながら反転の兆候が薄いため様子見。 |
| 12/16 19:41 | ⚪ HOLD | 7,093,978 | 0.00 | 48,617.59 | 0.00 | [gemini-3.5-flash-lite] 資金が不足しているため取引できません。 |
| 12/16 19:36 | ⚪ HOLD | 7,084,553 | 0.00 | 48,617.59 | 0.00 | [gemini-3.5-flash-lite] 資金不足により売買が不可能なため、今回は様子見（HOLD）とします。 |
| 12/16 19:31 | ⚪ HOLD | 7,092,060 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドでボリンジャーバンド下限付近だが下落圧力が強く、明確な反転シグナルが出るまで様子見。 |
| 12/16 19:28 | ⚪ HOLD | 7,092,984 | 0.00 | 48,617.59 | 0.68 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足ともに下落トレンド継続中。直近15分足も安値引けで反発失敗のためエントリーを見送り様子見。 |
| 12/16 19:26 | ⚪ HOLD | 7,118,257 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でRSIも低下傾向。ボリンジャー下限付近での底固めを確認するため様子見。 |
| 12/16 19:20 | ⚪ HOLD | 7,120,068 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンドでRSIも低めだが、直近の急落後のボラティリティを考慮し様子見。 |
| 12/16 19:15 | ⚪ HOLD | 7,144,834 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で下落圧力が強いため、新規買いは見送り様子見とする。 |
| 12/16 19:11 | ⚪ HOLD | 7,129,592 | 0.00 | 48,617.59 | 0.68 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドで15分足MACDも弱気。急落後の自律反発は出来高乏しく、取引コスト見合いの期待値が低いため様子見。 |
| 12/16 19:06 | ⚪ HOLD | 7,103,904 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足及び15分足ともに明確なダウントendが継続中で、ボリンジャー下限付近での推移。様子見が賢明。 |
| 12/16 19:01 | ⚪ HOLD | 7,105,052 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャーバンド下限付近だが、明確な底打ちサイン確認まで様子見。 |
| 12/16 18:56 | ⚪ HOLD | 7,113,816 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中でMACDも下落優勢。ボリンジャーバンド下限付近だが明確な反転シグナル確認まで様子見。 |
| 12/16 18:51 | ⚪ HOLD | 7,108,162 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足は明確なダウントレンドであり、下落後のもみ合い中。さらなる値固めを確認するため様子見。 |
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
