# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-18 00:15:09 JST` / 状態更新: `2026-12-18 00:15:07 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,899.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,100.75 円（-2.20%）** |
| **最新 BTC/JPY 価格** | 7,392,832 円 |
| **現金残高（JPY）** | 48,899.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 7 / 7 / 1378（監視ログ 45379 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/18 00:15 | ⚪ HOLD | 7,392,832 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが直近でボラティリティが高く調整中のため様子見 |
| 12/18 00:10 | ⚪ HOLD | 7,390,988 | 0.00 | 48,899.25 | 0.50 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は上昇トレンドですが直近急上昇後の調整局面のため、様子見します。 |
| 12/18 00:05 | ⚪ HOLD | 7,417,208 | 0.00 | 48,899.25 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンドの上限付近まで急上昇したため、ボラティリティを考慮して様子見とします。 |
| 12/18 00:03 | ⚪ HOLD | 7,468,213 | 0.00 | 48,899.25 | 0.60 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド上限を超えて買われ過ぎており、直近の急騰後の高値圏のため新規買いは見送り様子見。 |
| 12/18 00:01 | ⚪ HOLD | 7,441,522 | 0.00 | 48,899.25 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は上昇トレンドですが現在ボリンジャーバンド上限付近で加熱感があり、様子見します。 |
| 12/18 00:01 | ⚪ HOLD | 7,414,168 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近急騰後の高値圏にあり、少し様子見します。 |
| 12/17 23:42 | ⚪ HOLD | 7,312,665 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが15分足はボリンジャー下限付近で方向感に欠けるため様子見。 |
| 12/17 23:37 | ⚪ HOLD | 7,302,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足は下落モメンタム継続中だが、1時間足は上昇トレンドのため様子見。 |
| 12/17 23:31 | ⚪ HOLD | 7,315,920 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足でボリンジャーバンド下限付近での推移だが、MACDは依然として弱気で方向感が乏しいため様子見。 |
| 12/17 23:28 | ⚪ HOLD | 7,306,950 | 0.00 | 48,899.25 | 0.57 | [合議 2/3 HOLD (3.5-flash:BUY, 3.6-flash:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇トレンド維持も、15分足のMACD陰転・下落勢いが継続中。1時間足SMA20（約726万円）付近での下げ止まり確認を優先し静観。 |
| 12/17 23:26 | ⚪ HOLD | 7,280,570 | 0.00 | 48,899.25 | 0.71 | [合議 2/3 HOLD (Hydrogen:HOLD, 3.6-flash:HOLD, 3.5-flash-lite:BUY)] 1時間足は上昇傾向だが15分足で出来高増を伴う下落直後。BB下限や1時間足SMA20付近での下げ止まり確認を待つ。 |
| 12/17 23:21 | ⚪ HOLD | 7,307,379 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足で下落トレンド継続中でMACDヒストグラムもマイナスだが、上位足は上昇トレンドのため様子見。 |
| 12/17 23:16 | ⚪ HOLD | 7,325,001 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足で短期的下落トレンド継続中かつMACDヒストグラムが負のため様子見。 |
| 12/17 22:56 | ⚪ HOLD | 7,344,700 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足でMACDがシグナルを下回りモメンタムが弱いため、明確な押し目や反転を確認するまで様子見。 |
| 12/17 22:51 | ⚪ HOLD | 7,334,796 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足でMACDがシグナルを下回っており下落圧力が続いているため、様子見（HOLD）とします。 |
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
