# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 00:59:50 JST` / 状態更新: `2026-12-15 00:56:12 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,928.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-71.95 円（-0.14%）** |
| **最新 BTC/JPY 価格** | 7,616,548 円 |
| **現金残高（JPY）** | 49,928.05 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 2 / 2 / 523（監視ログ 23716 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 00:56 | ⚪ HOLD | 7,610,028 | 0.00 | 49,928.05 | 0.40 | [gemini-3.5-flash-lite] 上位足がダウントレンド中でボラティリティが高いため、明確な押し目形成を確認するまで様子見。 |
| 12/15 00:51 | ⚪ HOLD | 7,620,000 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントendであり、高値圏でボラティリティがあるため様子見 |
| 12/15 00:45 | ⚪ HOLD | 7,642,406 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、直近の急騰でボリンジャーバンド上限を超過しているため様子見。 |
| 12/15 00:41 | ⚪ HOLD | 7,630,000 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド上限付近へ急騰したが、上位足がダウントレント中のため様子見。 |
| 12/15 00:36 | ⚪ HOLD | 7,638,858 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 1時間足はダウントレンド中で上値が重く、ボリンジャーバンド上限を超過しているため様子見とする。 |
| 12/15 00:31 | ⚪ HOLD | 7,639,976 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 15分足で急騰しボリンジャーバンド上限を超過、上位足はダウントrendsのため様子見。 |
| 12/15 00:29 | ⚪ HOLD | 7,639,869 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で、直近の急上昇もボリンジャーバンド上限を超えており、様子見が妥当。 |
| 12/15 00:24 | ⚪ HOLD | 7,631,277 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中であり、直近の急騰でボリンジャーバンド上限を超過しているため様子見する。 |
| 12/15 00:19 | ⚪ HOLD | 7,620,983 | 0.00 | 49,928.05 | 0.57 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足はダウントレンド中で、ボリンジャーバンドの上限に達しており、慎重姿勢を維持。 |
| 12/15 00:15 | ⚪ HOLD | 7,589,514 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントendで、ボリンジャーバンド中央付近に位置しており明確な方向感がないため見送り。 |
| 12/15 00:13 | ⚪ HOLD | 7,586,128 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で上下の振れ幅が大きく、明確な優位性が見当たらないため様子見。 |
| 12/15 00:07 | ⚪ HOLD | 7,597,096 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンド中で、方向感が不明確なため様子見。 |
| 12/15 00:02 | ⚪ HOLD | 7,601,045 | 0.00 | 49,928.05 | 0.50 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] 上位足はダウントレンド継続中でボラティリティが高いため、様子見を維持する。 |
| 12/15 00:01 | ⚪ HOLD | 7,568,853 | 0.00 | 49,928.05 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でMACDも弱気。下値模索の局面であり、明確な反転シグナルを確認するまで様子見。 |
| 12/14 23:56 | ⚪ HOLD | 7,560,373 | 0.00 | 49,928.05 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドでRSIも低いため様子見。 |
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
