# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 19:15:04 JST` / 状態更新: `2026-12-16 19:11:21 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,617.59 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,382.41 円（-2.76%）** |
| **最新 BTC/JPY 価格** | 7,144,834 円 |
| **現金残高（JPY）** | 48,617.59 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 5 / 5 / 1032（監視ログ 36611 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 19:11 | ⚪ HOLD | 7,129,592 | 0.00 | 48,617.59 | 0.68 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドで15分足MACDも弱気。急落後の自律反発は出来高乏しく、取引コスト見合いの期待値が低いため様子見。 |
| 12/16 19:06 | ⚪ HOLD | 7,103,904 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足及び15分足ともに明確なダウントendが継続中で、ボリンジャー下限付近での推移。様子見が賢明。 |
| 12/16 19:01 | ⚪ HOLD | 7,105,052 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャーバンド下限付近だが、明確な底打ちサイン確認まで様子見。 |
| 12/16 18:56 | ⚪ HOLD | 7,113,816 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中でMACDも下落優勢。ボリンジャーバンド下限付近だが明確な反転シグナル確認まで様子見。 |
| 12/16 18:51 | ⚪ HOLD | 7,108,162 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足は明確なダウントレンドであり、下落後のもみ合い中。さらなる値固めを確認するため様子見。 |
| 12/16 18:46 | ⚪ HOLD | 7,118,700 | 0.00 | 48,617.59 | 0.85 | [gemini-3.6-flash] 上位足・15分足共に明確な下落トレンドでありMACDも拡大中。直近の急落後に明確な底打ちサインが確認できないため静観。 |
| 12/16 18:41 | ⚪ HOLD | 7,118,701 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャーバンド下限付近に位置しており、様子見が賢明。 |
| 12/16 18:36 | ⚪ HOLD | 7,114,768 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 1時間足はダウントレンド継続中。RSI低下も下値支持帯付近のため、トレンド反転の確証が得られるまで様子見。 |
| 12/16 18:31 | ⚪ HOLD | 7,111,683 | 0.00 | 48,617.59 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でボリンジャー下限付近。下落急ピッチだが早計な買いは避け様子見。 |
| 12/16 18:29 | ⚪ HOLD | 7,102,882 | 0.00 | 48,617.59 | 0.52 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足共に強い下落トレンド中。出来高を伴う急落直後で、底打ちシグナルが未確認のため静観。 |
| 12/16 18:23 | 🔴 SELL | 7,076,584 | 58.41 | 48,617.59 | 0.80 | [合議 2/3 SELL (3.6-flash:SELL, 3.6-flash:SELL, 3.5-flash-lite:HOLD)] 高出来高を伴う直近急落で一時ストップロス水準を割り込みました。1時間足も明確な下落トレンドが続いており、さらなる損失拡大を防ぐため即座に手仕舞い決済します。 |
| 12/16 18:20 | ⚪ HOLD | 7,112,900 | 0.00 | 48,945.94 | 0.63 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足共に下落モメンタムが強いが設定中SL（7,050,000円）には未達。RSI 34と売られ過ぎ領域に近いため、SL遵守の上で一端HOLD。 |
| 12/16 18:15 | ⚪ HOLD | 7,162,214 | 0.00 | 49,251.88 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で底堅く推移しているため、さらなる下落リスクを見極めつつ保有継続。 |
| 12/16 18:11 | ⚪ HOLD | 7,157,480 | 0.00 | 49,203.72 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で売られ過ぎだが下落トレンド中。ホールドして反発を待つ。 |
| 12/16 18:06 | ⚪ HOLD | 7,154,566 | 0.00 | 49,180.99 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。下落トレンド継続中だが、売られすぎ水準のため様子見。 |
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
