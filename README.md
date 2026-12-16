# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 03:59:58 JST` / 状態更新: `2026-12-17 03:55:34 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,189.59 円** |
| **損益（初期 50,000 円比）** | 📉 **-810.41 円（-1.62%）** |
| **最新 BTC/JPY 価格** | 7,045,162 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00698199 BTC |
| **平均取得単価** | 6,963,291 円 |
| **損切り / 利確ライン** | 7,023,008 円 / 7,120,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 6 / 5 / 1132（監視ログ 39112 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 03:55 | ⚪ HOLD | 7,033,241 | 0.00 | 49,097.50 | 0.65 | [gemini-3.5-flash-lite] MACDヒストグラムがプラス圏に転換し直近で上昇モメンタムが出ていますが、上位足はダウントレント中のため様子見を継続します。 |
| 12/17 03:50 | ⚪ HOLD | 7,043,419 | 0.00 | 49,124.58 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド上限近辺まで急上昇。上位足はダウントレンド継続中のため、利益を一部維持しつつ様子見。 |
| 12/17 03:47 | ⚪ HOLD | 7,004,398 | 0.00 | 48,940.34 | 0.65 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 15分足でSMA20と700万円を上抜けMACDも改善。反発局面のため利確目標706万円付近まで保有継続。 |
| 12/17 03:45 | ⚪ HOLD | 6,975,570 | 0.00 | 48,738.35 | 0.65 | [gemini-3.5-flash-lite] 上位足は下降トレンド継続だが、直近の直近ローソク足は持ち直しており様子見。 |
| 12/17 03:44 | ⚪ HOLD | 6,975,956 | 0.00 | 48,692.58 | 0.65 | [gemini-3.5-flash-lite] 上位足はダウントレンド中ですが直近で反発の動きがあり、ポジションを維持して様子見。 |
| 12/17 03:39 | ⚪ HOLD | 6,957,645 | 0.00 | 48,567.32 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は下降トレンドだがMACDのヒストグラムは改善傾向。微小な含み損のためポジションを維持する。 |
| 12/17 03:36 | ⚪ HOLD | 6,933,267 | 0.00 | 48,407.99 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドだが、RSIが売られすぎ圏にあり下値模索中のためポジションを維持。 |
| 12/17 03:30 | ⚪ HOLD | 6,926,648 | 0.00 | 48,379.83 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準に接近し下落圧力が継続中だが、ボリンジャー下限付近での踏みとどまりを期待し保有継続。 |
| 12/17 03:26 | ⚪ HOLD | 6,922,250 | 0.00 | 48,335.19 | 0.60 | [gemini-3.5-flash-lite] 15分足RSIが売られすぎ圏に近く、MACDヒストグラムも底固めを示唆しているため下落一服を待ちホールド。 |
| 12/17 03:21 | ⚪ HOLD | 6,914,412 | 0.00 | 48,334.59 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが下落トレンド継続中。含み損わずかで、ボラティリティを考慮しポジションを維持します。 |
| 12/17 03:16 | ⚪ HOLD | 6,912,085 | 0.00 | 48,253.09 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ圏ですが上位足のダウントランス継続中のため、ポジションを維持して様子見。 |
| 12/17 03:11 | ⚪ HOLD | 6,928,742 | 0.00 | 48,401.96 | 0.60 | [gemini-3.5-flash-lite] 1時間足のダウントレンド継続中でRSIも売られ過ぎ圏ですが、保有ポジションの含み損はわずかで直近安値近辺の推移のため、様子見を継続します。 |
| 12/17 03:06 | ⚪ HOLD | 6,939,180 | 0.00 | 48,440.98 | 0.60 | [gemini-3.5-flash-lite] 1h足はダウントレンドだが15分足でRSIが低下し売られ過ぎ圏に接近。ポジションを継続して様子見。 |
| 12/17 03:01 | ⚪ HOLD | 6,931,387 | 0.00 | 48,385.05 | 0.65 | [gemini-3.5-flash-lite] 1時間足はダウントレンドだが15分足RSIは売られ過ぎ圏から回復基調であり、ポジションを継続して様子見する。 |
| 12/17 02:56 | ⚪ HOLD | 6,939,135 | 0.00 | 48,446.12 | 0.65 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ圏にあり下落圧力が一服。上位足はダウントレンドだが現状ポジションを継続して様子見。 |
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
