# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 12:44:58 JST` / 状態更新: `2026-12-16 12:41:10 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,898.58 円** |
| **損益（初期 50,000 円比）** | 📉 **-101.42 円（-0.20%）** |
| **最新 BTC/JPY 価格** | 7,254,374 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,120,000 円 / 7,380,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 953（監視ログ 34549 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 12:41 | ⚪ HOLD | 7,249,793 | 0.00 | 49,885.61 | 0.65 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムがプラス圏で推移し持ち直し基調。含み損小幅のため、現状維持で様子見。 |
| 12/16 12:36 | ⚪ HOLD | 7,260,216 | 0.00 | 49,964.80 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] MACDヒストグラムがプラス圏で推移し、ボリンジャーバンド上部付近を維持しているため継続保有。 |
| 12/16 12:31 | ⚪ HOLD | 7,232,969 | 0.00 | 49,771.27 | 0.65 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド中央付近、MACDシグナル上で保ち合い。トレンドは様子見でHOLD。 |
| 12/16 12:26 | ⚪ HOLD | 7,244,301 | 0.00 | 49,829.63 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド中央付近で推移。MACDヒストグラムはプラス圏だが上値は重く様子見。 |
| 12/16 12:20 | ⚪ HOLD | 7,255,463 | 0.00 | 49,868.83 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド中央付近で推移。MACDヒストグラムはプラス圏を維持しており、現在のポジションを継続保有する。 |
| 12/16 12:15 | ⚪ HOLD | 7,255,938 | 0.00 | 49,920.05 | 0.65 | [gemini-3.5-flash-lite] MACDがゴールデンクロス中でボリンジャーバンドの上位に位置しており、現状は保有継続が妥当。 |
| 12/16 12:11 | ⚪ HOLD | 7,258,737 | 0.00 | 49,909.68 | 0.65 | [gemini-3.5-flash-lite] 15分足MACDはゴールデンクロスを維持し上昇傾向だが、上位足はダウントREND。現在微小な含み損のため様子見。 |
| 12/16 12:06 | ⚪ HOLD | 7,245,710 | 0.00 | 49,826.18 | 0.65 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド中央付近、MACDヒストグラムはプラス圏維持。現在の小幅な調整は許容範囲でHOLD。 |
| 12/16 12:01 | ⚪ HOLD | 7,261,772 | 0.00 | 49,949.80 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムがプラス圏で推移し反発傾向にあるため、ボリンジャーバンド上値近辺までの上昇を期待して保有を継続。 |
| 12/16 11:56 | ⚪ HOLD | 7,271,347 | 0.00 | 49,955.68 | 0.60 | [gemini-3.5-flash-lite] 15分足でMACDが好転し上昇中。ボリンジャーバンド上部付近のため、一旦ホールドして様子を見る。 |
| 12/16 11:51 | ⚪ HOLD | 7,264,576 | 0.00 | 49,955.75 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムが正に転じ反発基調ですが、1時間足はダウントレントのため様子見します。 |
| 12/16 11:45 | ⚪ HOLD | 7,260,945 | 0.00 | 49,996.77 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムはプラス圏に転換し上昇モメンタム継続。ボリンジャーバンド中央付近で推移しており、目標値に向けホールドを継続。 |
| 12/16 11:44 | ⚪ HOLD | 7,266,477 | 0.00 | 49,987.49 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムのプラス推移と直近の陽線拡大を評価し、追加の上昇余地を見るためポジションを保持します。 |
| 12/16 11:39 | ⚪ HOLD | 7,267,381 | 0.00 | 49,824.80 | 0.68 | [合議 1/1 HOLD (Hydrogen:HOLD)] 15分足で出来高増を伴う上昇とMACD好転、1時間足MACDも改善中。反転上昇の余地ありと見てHOLD。 |
| 12/16 11:36 | ⚪ HOLD | 7,232,122 | 0.00 | 49,761.79 | 0.65 | [gemini-3.5-flash-lite] MACDがゴールデンクロス中で緩やかな戻り基調ですが、上位足はダウントrennのためHOLDして様子見します。 |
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
