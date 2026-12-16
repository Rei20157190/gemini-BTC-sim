# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 00:59:52 JST` / 状態更新: `2026-12-17 00:57:02 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,508.06 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,491.94 円（-2.98%）** |
| **最新 BTC/JPY 価格** | 6,950,136 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00698199 BTC |
| **平均取得単価** | 6,963,291 円 |
| **損切り / 利確ライン** | 6,840,000 円 / 7,080,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 6 / 5 / 1098（監視ログ 38269 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 00:57 | ⚪ HOLD | 6,939,145 | 0.00 | 48,463.86 | 0.65 | [合議 1/1 HOLD (Hydrogen:HOLD)] 15分足RSI21.7・1時間足RSI28.1と売られ過ぎ水準でBB下限付近。下値模索も自律反発余地があり損切り684万円を維持してホールド。 |
| 12/17 00:51 | ⚪ HOLD | 6,966,963 | 0.00 | 48,624.41 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域で底固め中。ボリンジャー下限付近のため現ポジションは継続。 |
| 12/17 00:46 | ⚪ HOLD | 6,949,196 | 0.00 | 48,502.59 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準(23)に達しボリンジャー下限付近のため底打ち反発の余地を考慮して保有継続。 |
| 12/17 00:44 | 🟢 BUY | 6,954,935 | 58.34 | 48,511.33 | 0.65 | [合議 1/1 BUY (3.5-flash-lite:BUY)] 15分足RSIが22.48と強い売られ過ぎを示し、ボリンジャーバンド下限を大きく逸脱。短期的な反発を狙う。 |
| 12/17 00:42 | ⚪ HOLD | 6,923,562 | 0.00 | 48,617.59 | 0.54 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 1時間足下降トレンド中で直近15分足も出来高を伴い安値引けで続落中。RSIは売られ過ぎ水準だが、反転の兆候を確認するまで様子見。 |
| 12/17 00:37 | ⚪ HOLD | 6,950,000 | 0.00 | 48,617.59 | 0.60 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎだがダウントレンド中で下落圧力も強い。資金も少額のため様子見。 |
| 12/17 00:33 | ⚪ HOLD | 6,975,001 | 0.00 | 48,617.59 | 0.75 | [gemini-3.6-flash] 1時間足・15分足ともに下降トレンドが継続中。RSIは売られすぎ水準だがMACDの陰転拡大とボリンジャー下限突破が続いており、明確な下げ止まりを確認できるまで静観を維持。 |
| 12/17 00:26 | ⚪ HOLD | 6,978,810 | 0.00 | 48,617.59 | 0.00 | [gemini-3.5-flash-lite] 強いダウントレンド中でRSIが売られ過ぎ水準にあるが、下落圧力が継続しているため様子見する。 |
| 12/17 00:20 | ⚪ HOLD | 6,990,000 | 0.00 | 48,617.59 | 0.68 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足ともに下落トレンドで700万円の節目を割り込み安値更新中。RSIは売られ過ぎ圏だが反発確認がなく、落ちるナイフを避けて様子見。 |
| 12/17 00:16 | ⚪ HOLD | 7,014,935 | 0.00 | 48,617.59 | 0.70 | [gemini-3.6-flash] 1時間足・15分足ともに下降トレンドが継続中。RSIは売られ過ぎ領域だが反転確定サインがなく静観。 |
| 12/17 00:12 | ⚪ HOLD | 7,023,241 | 0.00 | 48,617.59 | 0.00 | [gemini-3.5-flash-lite] 資金不足および下落トレンド継続中のため様子見 |
| 12/17 00:06 | ⚪ HOLD | 7,011,802 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近かつRSI売られ過ぎですが、上位足がダウントレンドのため様子見。 |
| 12/17 00:01 | ⚪ HOLD | 7,011,560 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足は明確なダウントレンドでRSIも売られ過ぎ領域ですが、下落モメンタムが強く、安値での逆張り買いは見送ります。 |
| 12/16 23:55 | ⚪ HOLD | 7,030,000 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でRSIも低いが、ボリンジャー下限付近での底固めを確認するため様子見。 |
| 12/16 23:49 | ⚪ HOLD | 7,011,744 | 0.00 | 48,617.59 | 0.80 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, 3.6-flash:HOLD)] 上位足・下位足ともに強い下落トレンドが継続中。RSI売られすぎだが下げ止まりの反転シグナルがないため静観。 |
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
