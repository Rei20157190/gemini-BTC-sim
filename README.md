# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 17:44:57 JST` / 状態更新: `2026-12-17 17:41:21 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,361.31 円** |
| **損益（初期 50,000 円比）** | 📉 **-638.69 円（-1.28%）** |
| **最新 BTC/JPY 価格** | 7,336,246 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672695 BTC |
| **平均取得単価** | 7,323,867 円 |
| **損切り / 利確ライン** | 7,280,000 円 / 7,450,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 7 / 6 / 1309（監視ログ 43674 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 17:41 | ⚪ HOLD | 7,325,000 | 0.00 | 49,276.60 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド内に収まっており、ポジションを継続して様子見します。 |
| 12/17 17:36 | ⚪ HOLD | 7,322,553 | 0.00 | 49,315.92 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。直近の調整局面ですがサポート付近で推移しており、保有を継続して様子見します。 |
| 12/17 17:31 | ⚪ HOLD | 7,318,795 | 0.00 | 49,233.98 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。微小な含み損だが、主要移動平均線の推移を見守るためホールド。 |
| 12/17 17:26 | ⚪ HOLD | 7,324,234 | 0.00 | 49,280.16 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しており、現在の値動きも健全な範囲内。ポジションを維持して様子見する。 |
| 12/17 17:20 | ⚪ HOLD | 7,324,535 | 0.00 | 49,233.74 | 0.65 | [gemini-3.5-flash-lite] 上位足のアップトレンドは継続しており、ボリンジャーバンド中央付近で推移中。ポジションを維持し様子見。 |
| 12/17 17:15 | ⚪ HOLD | 7,334,216 | 0.00 | 49,336.90 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド上限近辺で推移しており様子見。 |
| 12/17 17:11 | ⚪ HOLD | 7,300,001 | 0.00 | 49,180.25 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中であり、一時的な押し目形成の範囲内と判断しポジションを維持する。 |
| 12/17 17:06 | ⚪ HOLD | 7,307,530 | 0.00 | 49,163.94 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンド維持も短期的押し目中。含み損僅少のためホールド継続。 |
| 12/17 17:01 | ⚪ HOLD | 7,322,541 | 0.00 | 49,253.42 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。微小な含み損だがボリンジャーバンド中央付近で推移しており様子見。 |
| 12/17 16:56 | ⚪ HOLD | 7,345,678 | 0.00 | 49,409.31 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中で、価格はボリンジャー上限近辺で推移。含み益あり現状維持で追随する。 |
| 12/17 16:51 | ⚪ HOLD | 7,340,097 | 0.00 | 49,376.47 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド継続中で、現在ボリンジャーバンドの上限近辺。利益を伸ばすためホールド。 |
| 12/17 16:45 | ⚪ HOLD | 7,339,000 | 0.00 | 49,383.02 | 0.75 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でBB上限付近に位置。利益が出ているためホールドを継続。 |
| 12/17 16:41 | ⚪ HOLD | 7,335,944 | 0.00 | 49,332.20 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中でボリンジャーバンドの上限付近に位置しています。利益を伸ばすために保有を継続します。 |
| 12/17 16:36 | ⚪ HOLD | 7,330,416 | 0.00 | 49,299.33 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持しボリンジャーバンド上部付近に位置。現状はホールドしてさらなる上昇を期待。 |
| 12/17 16:31 | ⚪ HOLD | 7,327,292 | 0.00 | 49,293.99 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド上限付近で推移しており、ホールドして利を伸ばす方針。 |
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
