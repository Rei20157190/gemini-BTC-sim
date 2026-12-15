# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 21:29:41 JST` / 状態更新: `2026-12-15 21:26:04 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,733.55 円** |
| **損益（初期 50,000 円比）** | 📉 **-266.45 円（-0.53%）** |
| **最新 BTC/JPY 価格** | 7,385,704 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,250,000 円 / 7,450,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 757（監視ログ 29713 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 21:26 | ⚪ HOLD | 7,370,477 | 0.00 | 49,599.25 | 0.65 | [gemini-3.5-flash-lite] MACDは強気、ボリンジャーバンド上部付近で推移。上位足はダウントレンドだが足元反発の動きを継続中で保有継続。 |
| 12/15 21:20 | ⚪ HOLD | 7,372,007 | 0.00 | 49,589.40 | 0.65 | [gemini-3.5-flash-lite] ボリンジャー上限手前で推移しMACDも強いが、上位足のトレンドが下向きのためポジションを維持して様子見する。 |
| 12/15 21:15 | ⚪ HOLD | 7,378,475 | 0.00 | 49,641.40 | 0.70 | [gemini-3.5-flash-lite] 15分足はボリンジャー上限に近くRSIも強気ですが上位足が下落トレンドのため、現状は利食い・損切り水準を維持してホールドします。 |
| 12/15 21:11 | ⚪ HOLD | 7,379,022 | 0.00 | 49,658.97 | 0.60 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限近辺かつRSIが67を超えやや買われすぎだが、MACDは強気。上位足は下降トレンドのため利食いに備えつつHOLD。 |
| 12/15 21:06 | ⚪ HOLD | 7,366,437 | 0.00 | 49,580.28 | 0.65 | [gemini-3.5-flash-lite] MACDは強気だが上位足はダウントレンド。ボリンジャー上限付近で推移しており様子見。ポジション保持。 |
| 12/15 21:01 | ⚪ HOLD | 7,367,064 | 0.00 | 49,578.49 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺で推移し、MACDも好転維持。含み損縮小を期待し、現在のポジションをホールド。 |
| 12/15 20:56 | ⚪ HOLD | 7,347,907 | 0.00 | 49,449.57 | 0.70 | [gemini-3.5-flash-lite] 15分足で強気MACDと上昇モメンタム継続中だが上値抵抗帯に近づいているため、利益目標に向けて継続保有。 |
| 12/15 20:51 | ⚪ HOLD | 7,351,618 | 0.00 | 49,474.54 | 0.65 | [gemini-3.5-flash-lite] MACDは好転中でRSIも中立圏の64。ボリンジャーバンド上限に近く一旦保有継続。 |
| 12/15 20:46 | ⚪ HOLD | 7,365,653 | 0.00 | 49,587.78 | 0.60 | [gemini-3.5-flash-lite] MACDとRSIが強気を示しており、価格も上昇中のため保有を継続して利益を狙います。 |
| 12/15 20:26 | ⚪ HOLD | 7,351,543 | 0.00 | 49,461.94 | 0.65 | [gemini-3.5-flash-lite] 15分足の上昇モメンタムが継続中。ボリンジャーバンド上方に位置し利益圏回復を狙うため現状維持。 |
| 12/15 20:21 | ⚪ HOLD | 7,345,001 | 0.00 | 49,430.01 | 0.65 | [gemini-3.5-flash-lite] MACD強気継続とボリンジャーバンド上部での推移を考慮し、ポジションを保有して様子見します。 |
| 12/15 20:15 | ⚪ HOLD | 7,358,291 | 0.00 | 49,521.85 | 0.65 | [gemini-3.5-flash-lite] MACD上昇やボリンジャーバンド上部での推移により強気維持。さらなる利幅を狙い保有継続。 |
| 12/15 20:11 | ⚪ HOLD | 7,357,006 | 0.00 | 49,511.44 | 0.70 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限近辺かつRSIが高めだが、MACDは強気でありホルダーとして動向を注視する。 |
| 12/15 20:06 | ⚪ HOLD | 7,357,845 | 0.00 | 49,489.44 | 0.65 | [gemini-3.5-flash-lite] 15分足のMACD好転やボリンジャー上限付近への上昇で含み損縮小中。上位足は下落トレンドだが勢いを注視。 |
| 12/15 20:01 | ⚪ HOLD | 7,359,927 | 0.00 | 49,531.17 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムの拡大と上昇トレンド継続。ボリンジャー上限に接近中のため様子見 |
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
