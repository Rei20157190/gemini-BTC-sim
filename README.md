# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 22:29:49 JST` / 状態更新: `2026-12-17 22:26:42 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,899.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,100.75 円（-2.20%）** |
| **最新 BTC/JPY 価格** | 7,352,515 円 |
| **現金残高（JPY）** | 48,899.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 7 / 7 / 1359（監視ログ 44996 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 22:26 | ⚪ HOLD | 7,341,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近の短期調整が続いており、明確な買いシグナルが出るまで様子見します。 |
| 12/17 22:21 | ⚪ HOLD | 7,352,088 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 短期的な下落から中立圏に回帰中で、ボラティリティとトレンドの方向性を見極めるため様子見。 |
| 12/17 22:16 | ⚪ HOLD | 7,350,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 短期的な下落トレンドが継続中であり、上位足の強気と拮抗しているため様子見とする。 |
| 12/17 22:11 | ⚪ HOLD | 7,351,385 | 0.00 | 48,899.25 | 0.40 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド中だが、短期的調整局面でMACDヒストグラムが負のため様子見。 |
| 12/17 22:06 | ⚪ HOLD | 7,353,673 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 短期的な下落調整中であり、明確な反発シグナルを確認するまで様子見。 |
| 12/17 22:01 | ⚪ HOLD | 7,347,353 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] MACDヒストグラムがマイナス圏で推移し、直近の下落モメンタムが継続中のため様子見 |
| 12/17 21:43 | ⚪ HOLD | 7,400,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的にはボリンジャー上限付近で推移しており様子見とします。 |
| 12/17 21:37 | ⚪ HOLD | 7,411,137 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがRSIがやや高めでボリンジャーバンド上限近辺のため、慎重に様子見します。 |
| 12/17 21:32 | ⚪ HOLD | 7,414,290 | 0.00 | 48,899.25 | 0.68 | [gemini-3.6-flash] 1時間足は上昇トレンドだが、15分足RSIが69.4と高水準で出来高も低下中。高価格帯での高値掴みを避け調整待ちのためHOLD。 |
| 12/17 21:26 | ⚪ HOLD | 7,408,155 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがRSIが買われすぎ圏に近く、現在ボリンジャーバンドの上限付近のため様子見します。 |
| 12/17 21:21 | ⚪ HOLD | 7,405,278 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移しRSIも高いため、新規買いは見送り様子見。 |
| 12/17 21:15 | ⚪ HOLD | 7,411,741 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] RSIが約69と買われすぎ圏に近く、ボリンジャーバンドの上限付近のため、新規買いは見送り様子見。 |
| 12/17 21:11 | ⚪ HOLD | 7,407,343 | 0.00 | 48,899.25 | 0.60 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですがボリンジャーバンドの上限付近(86.6%)に位置しRSIが高いため、新規買いは見送ります。 |
| 12/17 21:06 | ⚪ HOLD | 7,405,542 | 0.00 | 48,899.25 | 0.60 | [gemini-3.5-flash-lite] RSIが68とボリンジャーバンドの上限付近に達しており、短期的な過熱感があるため押し目を待ちます。 |
| 12/17 21:01 | ⚪ HOLD | 7,408,455 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] RSIが買われすぎ水準かつBB上限近辺でモメンタムが低下中のため、押し目を待つ。 |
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
