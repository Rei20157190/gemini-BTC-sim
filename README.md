# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2027-01-01 08:59:53 JST` / 状態更新: `2027-01-01 08:59:50 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,713.62 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,286.38 円（-2.57%）** |
| **最新 BTC/JPY 価格** | 8,048,001 円 |
| **現金残高（JPY）** | 3,758.97 円 |
| **BTC 保有量** | 0.00558580 BTC |
| **平均取得単価** | 8,225,593 円 |
| **損切り / 利確ライン** | 7,540,000 円 / 8,240,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 22 / 25 / 4139（監視ログ 115581 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の売買履歴（BUY / SELL のみ・最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 01/01 01:52 | 🟢 BUY | 7,968,461 | 4.51 | 48,229.18 | 0.71 | [合議 2/3 BUY 50% (Helium:HOLD, 3.6-flash:BUY, 3.5-flash-lite:BUY)] RSIが17.5と歴史的な売られすぎ水準に達しボリンジャーバンド下限も大きく突破したため、余力の一部で押し目買いを実施。 |
| 12/31 23:58 | 🟢 BUY | 8,206,831 | 7.38 | 49,479.09 | 0.71 | [合議 2/3 BUY 45% (Helium:HOLD, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 1時間足上昇トレンド中の押し目。15分足BB下限反発の兆候を受け残高50%でナンピン買い増し。 |
| 12/31 23:54 | 🟢 BUY | 8,207,113 | 16.40 | 49,486.64 | 0.72 | [合議 2/3 BUY 50% (Helium:HOLD, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 1時間足上昇トレンド中の15分足下限乖離に伴う押し目買い。分割購入で平均取得単価の引き下げを図る。 |
| 12/31 19:40 | 🟢 BUY | 8,266,592 | 26.84 | 49,665.75 | 0.67 | [合議 2/3 BUY 45% (Helium:BUY, 3.6-flash:BUY, 3.5-flash-lite:HOLD)] 1時間足が上昇トレンドのなか15分足でボリンジャーバンド下限付近まで調整したため打診買い。 |
| 12/31 15:51 | 🔴 SELL | 8,274,807 | 29.88 | 49,705.45 | 1.00 | [緊急自動損切り] 売気配(8276462円) <= 損切りライン(8279231円) |
| 12/31 10:56 | 🟢 BUY | 8,243,530 | 29.80 | 49,636.26 | 0.70 | [合議 2/2 BUY 50% (3.6-flash:BUY, 3.5-flash-lite:BUY)] 1時間足は上昇トレンド継続中。15分足の高値からの調整後、押し目からの再上昇の兆候が見られるため、資金の50%で分割買付を実施。 |
| 12/31 10:33 | 🔴 SELL | 8,302,536 | 1.93 | 49,671.06 | 1.00 | [緊急自動損切り] 売気配(8304197円) <= 損切りライン(8304984円) |
| 12/31 09:38 | 🔴 SELL | 8,233,128 | 1.91 | 49,659.86 | 0.81 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] RSI80超えおよびBB上限到達により短期過熱感が強いため、含み益+4.0%のポジションの50%を部分利確。 |
| 12/31 09:26 | 🔴 SELL | 8,223,253 | 3.82 | 49,658.26 | 0.80 | [合議 3/3 SELL 50% (Helium:SELL, Hydrogen:SELL, 3.5-flash-lite:SELL)] 含み益が約3.9%に達しRSIも78超と過熱気味のため、50%を部分利食いして利益を確保。 |
| 12/31 07:14 | 🔴 SELL | 8,070,814 | 7.51 | 49,544.54 | 0.74 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] 急騰によりRSI76・BB上限突破の過熱感があるため、ポジションの50%を利益確定します。 |
| 12/31 07:11 | 🔴 SELL | 8,070,693 | 15.01 | 49,553.12 | 0.83 | [合議 3/3 SELL 50% (Helium:SELL, 3.6-flash:SELL, 3.5-flash-lite:SELL)] 価格急騰により目標利確価格（808万円）に近接。RSI74.8と加熱感があるため半額部分利確を実施し利益確保。 |
| 12/30 17:24 | 🟢 BUY | 7,906,273 | 29.45 | 49,046.89 | 0.66 | [合議 3/3 BUY 50% (Helium:BUY, 3.6-flash:BUY, 3.5-flash-lite:BUY)] 1時間足が上昇トレンドにあり、15分足でもMACD陽転と平均線のゴールデンクロスが確認できるため、初回打診買いとして資金の50%でエントリー。 |
| 12/30 01:17 | 🔴 SELL | 7,824,795 | 41.01 | 49,085.29 | 1.00 | [緊急自動損切り] 売気配(7826360円) <= 損切りライン(8084800円) |
| 12/30 01:17 | 🟢 BUY | 7,842,504 | 17.94 | 49,196.79 | 0.72 | [合議 2/3 BUY 50% (Helium:HOLD, 3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] 含み損拡大中だが下位足で反発兆候があり、現金残高も十分なため一部追加購入（ナンピン）で平均取得単価を下げます。 |
| 12/25 22:03 | 🟢 BUY | 8,086,616 | 23.93 | 49,800.32 | 0.63 | [合議 3/3 BUY 40% (Helium:BUY, Hydrogen:BUY, 3.5-flash-lite:BUY)] 1時間足は上昇トレンド継続中。15分足BB下限付近への押し目かつRSI中立圏のため、資金の40%で打診買いし、続落時は1時間足SMA20付近での追撃余力を残す。 |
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
