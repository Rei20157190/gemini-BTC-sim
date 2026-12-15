# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 03:29:49 JST` / 状態更新: `2026-12-16 03:26:10 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,044.55 円** |
| **損益（初期 50,000 円比）** | 📈 **+44.55 円（+0.09%）** |
| **最新 BTC/JPY 価格** | 7,354,195 円 |
| **現金残高（JPY）** | 50,044.55 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 4 / 4 / 834（監視ログ 31422 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 03:26 | ⚪ HOLD | 7,366,516 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 直近の急騰後に高値圏でモメンタムが小康状態となっており、ボラティリティとコストを考慮して様子見。 |
| 12/16 03:21 | ⚪ HOLD | 7,382,198 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 直近で急上昇しボリンジャーバンド上限近辺にあるため、過熱感を警戒し一旦様子見する。 |
| 12/16 03:15 | ⚪ HOLD | 7,376,839 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 急伸後のボラティリティ高騰とレジスタンス近辺のため、ポジションを持たず様子見します。 |
| 12/16 03:13 | ⚪ HOLD | 7,367,736 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 直近で急騰したもののボラティリティが高いため、少し様子見する。 |
| 12/16 03:08 | ⚪ HOLD | 7,383,587 | 0.00 | 50,044.55 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 直近の急騰でボリンジャーバンド上限近辺に達しており、手数料を考慮すると新規買いは見送り。 |
| 12/16 03:08 | ⚪ HOLD | 7,411,174 | 0.00 | 50,044.55 | 0.61 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足が横ばい圏の中、直近15分足で+1.84%急騰しBB上限(91.7%)付近に到達。出来高伴わず反落リスクが高いため様子見。 |
| 12/16 03:06 | ⚪ HOLD | 7,379,207 | 0.00 | 50,044.55 | 0.47 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 直近で急上昇したものの、ボリンジャーバンド上限手前かつ短期的過熱感があるため様子見する。 |
| 12/16 03:05 | ⚪ HOLD | 7,331,229 | 0.00 | 50,044.55 | 0.50 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 方向感が定まらない小幅な保ち合い（サイドウェイズ）のため、様子見を継続します。 |
| 12/16 03:01 | ⚪ HOLD | 7,295,724 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントトレンド中で明確な方向感に欠けるため、ポジションを持たず様子見します。 |
| 12/16 02:59 | ⚪ HOLD | 7,277,413 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDは下向きでボラティリティと出来高が低下しており、明確なエントリーシグナルを待つため様子見。 |
| 12/16 02:54 | ⚪ HOLD | 7,274,481 | 0.00 | 50,044.55 | 0.45 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] MACD下落中で出来高も低く、方向感が明確でないため様子見します。 |
| 12/16 02:50 | ⚪ HOLD | 7,303,680 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] 方向感が定まらず取引ボリュームも低調なため、様子見を継続する。 |
| 12/16 02:45 | ⚪ HOLD | 7,298,868 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDはシグナルを下回っており方向感に乏しいため、様子見を継続します。 |
| 12/16 02:42 | ⚪ HOLD | 7,270,538 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDヒストグラムが弱気でボラティリティが低いため、様子見を継続します。 |
| 12/16 02:37 | ⚪ HOLD | 7,252,573 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDが弱気継続中でRSIも低下気味。下位足で下落圧力が強いため様子見を継続。 |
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
