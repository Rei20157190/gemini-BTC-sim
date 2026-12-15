# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 19:30:24 JST` / 状態更新: `2026-12-15 19:27:02 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,361.65 円** |
| **損益（初期 50,000 円比）** | 📉 **-638.35 円（-1.28%）** |
| **最新 BTC/JPY 価格** | 7,329,502 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,210,000 円 / 7,450,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 736（監視ログ 29120 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 19:27 | ⚪ HOLD | 7,335,544 | 0.00 | 49,358.69 | 0.65 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 15分足で上昇モメンタム継続中だが、ボリンジャー上限突破で過熱感あり。上位足は下降トレンドのため様子見。 |
| 12/15 19:26 | ⚪ HOLD | 7,408,678 | 0.00 | 49,464.15 | 0.77 | [合議 2/2 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD)] 15分足でMACD・ボリンジャーバンドの上限突破が確認でき、強い上昇モメンタムが継続中。平均取得単価付近まで復調しているため、利確目標に向けてHOLD。 |
| 12/15 19:25 | ⚪ HOLD | 7,326,861 | 0.00 | 49,309.93 | 0.75 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 15分足でBB上限突破とMACD好転伴う上昇勢いが継続中。買値復帰（742万円付近）および resistance 帯を目指して保有を継続。 |
| 12/15 19:22 | ⚪ HOLD | 7,299,999 | 0.00 | 49,127.15 | 0.75 | [gemini-3.6-flash] 15分足でSMA上昇・MACD強気クロスが継続し回復中。上位足抵抗線やTP目標の738万円に向け保有を継続。 |
| 12/15 18:58 | ⚪ HOLD | 7,269,504 | 0.00 | 48,929.49 | 0.75 | [gemini-3.6-flash] 15分足でMACDのゴールデンクロスと短期反発傾向が持続中であり、上位足の戻り高値・利確目標に向けて上昇を継続するためHOLD。 |
| 12/15 18:53 | ⚪ HOLD | 7,260,702 | 0.00 | 48,902.46 | 0.60 | [gemini-3.5-flash-lite] 15分足の短期的反発で含み損が縮小中。ボリンジャー上限に近づいており、上位足の下落トレンドに注意しつつ様子見。 |
| 12/15 18:47 | ⚪ HOLD | 7,272,714 | 0.00 | 48,934.62 | 0.73 | [合議 3/3 HOLD (3.6-flash:HOLD, 3.6-flash:HOLD, 3.6-flash:HOLD)] 15分足でMACD好転し短期上昇モメンタムが継続中。含み損縮小中でボリンジャー上限に迫るも、TP目標735万円に向け保有を継続。 |
| 12/15 18:46 | ⚪ HOLD | 7,246,602 | 0.00 | 48,767.82 | 0.68 | [gemini-3.6-flash] 15分足のMACDが好転し短期反発傾向。損切り水準（705万円）まで距離があり目標値(735万円)を目指し継続保持。 |
| 12/15 18:41 | ⚪ HOLD | 7,233,876 | 0.00 | 48,711.53 | 0.65 | [gemini-3.5-flash-lite] 15分足で回復基調だが上位足はダウントレンド。現在の含み損を抱えつつも、さらなる上値余地を期待してホールド。 |
| 12/15 18:36 | ⚪ HOLD | 7,240,894 | 0.00 | 48,720.64 | 0.65 | [gemini-3.5-flash-lite] MACDのゴールデンクロス継続とボリンジャーバンド上向き推移を評価し、一旦ポジションを維持して様子見。 |
| 12/15 18:31 | ⚪ HOLD | 7,237,982 | 0.00 | 48,723.38 | 0.65 | [gemini-3.5-flash-lite] 15分足で下値から回復基調にあるが上位足は依然ダウントレンド。保有ポジションの様子見を継続。 |
| 12/15 18:11 | ⚪ HOLD | 7,233,085 | 0.00 | 48,676.85 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムがプラスに転じ上昇モメンタム継続中だが、上位足はダウントレンドのためポジションをホールドして様子見。 |
| 12/15 18:06 | ⚪ HOLD | 7,225,940 | 0.00 | 48,628.76 | 0.65 | [gemini-3.5-flash-lite] 15分足でMACDが上向きに転じ反発中だが、上位足は下落トレンド。含み損縮小の動きを見極めるためHOLD。 |
| 12/15 18:01 | ⚪ HOLD | 7,232,798 | 0.00 | 48,654.15 | 0.65 | [gemini-3.5-flash-lite] 直近の反発で含み損が縮小中。上位足は下落トレンドだが、15分足の勢いを見極めるためホールド。 |
| 12/15 17:11 | ⚪ HOLD | 7,139,365 | 0.00 | 48,041.63 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが、RSIは売られ過ぎ水準から持ち直し中。ポジションを維持して様子見。 |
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
