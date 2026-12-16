# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 13:15:05 JST` / 状態更新: `2026-12-16 13:13:27 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,133.55 円** |
| **損益（初期 50,000 円比）** | 📈 **+133.55 円（+0.27%）** |
| **最新 BTC/JPY 価格** | 7,288,079 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,180,000 円 / 7,435,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 960（監視ログ 34718 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 13:13 | ⚪ HOLD | 7,287,084 | 0.00 | 50,121.69 | 0.70 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺で推移。上昇モメンタム継続中だが上値余地を慎重に見極めるためHOLD。 |
| 12/16 13:08 | ⚪ HOLD | 7,303,819 | 0.00 | 50,192.02 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限を上抜け上昇中ですが、上位足はダウントrentのため利益確定準備しつつ様子見。 |
| 12/16 13:03 | ⚪ HOLD | 7,316,894 | 0.00 | 50,340.77 | 0.65 | [合議 2/3 HOLD (3.5-flash-lite:SELL, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド上限突破とMACD好転により上昇中。含み益を伸ばすためホールド。 |
| 12/16 13:01 | ⚪ HOLD | 7,289,820 | 0.00 | 50,146.05 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に達し上昇が強まっているが、上位足は下落トレンド中のためポジションを継続して様子見。 |
| 12/16 12:56 | ⚪ HOLD | 7,255,486 | 0.00 | 49,912.48 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限近辺で推移しMACDヒストグラムもプラスを維持。ホールドしてさらなる上値を狙う。 |
| 12/16 12:50 | ⚪ HOLD | 7,255,478 | 0.00 | 49,906.51 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近で推移。MACDヒストグラムはプラス圏維持のためHOLDして様子見。 |
| 12/16 12:45 | ⚪ HOLD | 7,262,902 | 0.00 | 49,933.89 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムがプラス圏で推移しボリンジャーバンド上部に接近。上位足の動向を慎重に見極めつつ保有継続。 |
| 12/16 12:41 | ⚪ HOLD | 7,249,793 | 0.00 | 49,885.61 | 0.65 | [gemini-3.5-flash-lite] 15分足のMACDヒストグラムがプラス圏で推移し持ち直し基調。含み損小幅のため、現状維持で様子見。 |
| 12/16 12:36 | ⚪ HOLD | 7,260,216 | 0.00 | 49,964.80 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] MACDヒストグラムがプラス圏で推移し、ボリンジャーバンド上部付近を維持しているため継続保有。 |
| 12/16 12:31 | ⚪ HOLD | 7,232,969 | 0.00 | 49,771.27 | 0.65 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド中央付近、MACDシグナル上で保ち合い。トレンドは様子見でHOLD。 |
| 12/16 12:26 | ⚪ HOLD | 7,244,301 | 0.00 | 49,829.63 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド中央付近で推移。MACDヒストグラムはプラス圏だが上値は重く様子見。 |
| 12/16 12:20 | ⚪ HOLD | 7,255,463 | 0.00 | 49,868.83 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド中央付近で推移。MACDヒストグラムはプラス圏を維持しており、現在のポジションを継続保有する。 |
| 12/16 12:15 | ⚪ HOLD | 7,255,938 | 0.00 | 49,920.05 | 0.65 | [gemini-3.5-flash-lite] MACDがゴールデンクロス中でボリンジャーバンドの上位に位置しており、現状は保有継続が妥当。 |
| 12/16 12:11 | ⚪ HOLD | 7,258,737 | 0.00 | 49,909.68 | 0.65 | [gemini-3.5-flash-lite] 15分足MACDはゴールデンクロスを維持し上昇傾向だが、上位足はダウントREND。現在微小な含み損のため様子見。 |
| 12/16 12:06 | ⚪ HOLD | 7,245,710 | 0.00 | 49,826.18 | 0.65 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド中央付近、MACDヒストグラムはプラス圏維持。現在の小幅な調整は許容範囲でHOLD。 |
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
