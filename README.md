# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-14 07:14:55 JST` / 状態更新: `2026-12-14 07:11:32 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,703,020 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 305（監視ログ 17915 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/14 07:11 | ⚪ HOLD | 7,699,065 | 0.00 | 49,928.05 | 0.92 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドであり、15分足でもSMA5<SMA20かつMACD陰線のためルールに従い静観。 |
| 12/14 07:06 | ⚪ HOLD | 7,729,065 | 0.00 | 49,928.05 | 0.90 | [gemini-3.6-flash] 1時間足はレンジ傾向かつMACD陰転中で、15分足もSMA5<SMA20かつMACDヒストグラムが負のため、買い条件を満たさず静観。 |
| 12/14 07:00 | ⚪ HOLD | 7,738,701 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足トレンドがサイドウェイズかつMACDヒストグラムがマイナスであり、買い条件を満たさないため様子見。 |
| 12/14 06:56 | ⚪ HOLD | 7,731,684 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足がSIDEWAYSであり、15分足のMACDヒストグラムがマイナスで条件を満たさないため様子見。 |
| 12/14 06:50 | ⚪ HOLD | 7,728,701 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足がレンジ相場であり、マクロの上昇トレンド確認や15分足のMACDヒストグラムがマイナス圏にあるため見送り。 |
| 12/14 06:45 | ⚪ HOLD | 7,732,938 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSであり、15分足MACDヒストグラムがマイナス圏のため条件不一致。様子見。 |
| 12/14 06:41 | ⚪ HOLD | 7,741,448 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムがマイナスであり、新規買い条件を満たさないため様子見。 |
| 12/14 06:36 | ⚪ HOLD | 7,740,664 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSのためルール上新規BUYは不可。現金保有で条件が揃うのを待ちます。 |
| 12/14 06:31 | ⚪ HOLD | 7,741,599 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSであり、1時間足MACDヒストグラムが負のため、新規買いは見送り様子見。 |
| 12/14 06:26 | ⚪ HOLD | 7,741,795 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムが負のため、新規買いは見送り様子見。 |
| 12/14 06:21 | ⚪ HOLD | 7,745,855 | 0.00 | 49,928.05 | 0.80 | [gemini-3.5-flash-lite] 上位足トレンドがSIDEWAYSかつ1h MACDヒストグラムがマイナスのため、エントリー条件を満たさず様子見 |
| 12/14 06:15 | ⚪ HOLD | 7,745,855 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムが負のため、現時点での新規買いは見送ります。 |
| 12/14 06:11 | ⚪ HOLD | 7,751,033 | 0.00 | 49,928.05 | 0.85 | [gemini-3.6-flash] 1時間足トレンドがレンジ(SIDEWAYS)かつ1h MACDヒストグラムがマイナスのため買い条件を満たさず、静観します。 |
| 12/14 06:06 | ⚪ HOLD | 7,745,806 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足のトレンドがSIDEWAYSであり、MACDヒストグラムがマイナス圏にあるため買い条件を満たさず様子見。 |
| 12/14 06:01 | ⚪ HOLD | 7,740,000 | 0.00 | 49,928.05 | 0.85 | [gemini-3.5-flash-lite] 1時間足トレンドがSIDEWAYSかつMACDヒストグラムがマイナスであり、1hr上昇トレンドの条件を満たさないため見送り。 |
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
