# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 08:15:17 JST` / 状態更新: `2026-12-16 08:11:47 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,759.79 円** |
| **損益（初期 50,000 円比）** | 📉 **-240.21 円（-0.48%）** |
| **最新 BTC/JPY 価格** | 7,233,640 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,180,000 円 / 7,420,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 892（監視ログ 33029 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 08:11 | ⚪ HOLD | 7,255,882 | 0.00 | 49,937.70 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。1時間足は上昇トレンドのため現ポジションを維持。 |
| 12/16 08:06 | ⚪ HOLD | 7,263,729 | 0.00 | 49,978.88 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。上位足は上昇トレンドのためポジションを維持する。 |
| 12/16 08:01 | ⚪ HOLD | 7,271,331 | 0.00 | 49,996.40 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。上位足は上昇トレンド中であり、現在の含み損は軽微なためホールドして反発を待つ。 |
| 12/16 07:56 | ⚪ HOLD | 7,283,554 | 0.00 | 50,085.12 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で反発の兆し。1時間足トレンドは上向きのため保有継続。 |
| 12/16 07:51 | ⚪ HOLD | 7,273,226 | 0.00 | 50,028.45 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で下落が一服。1時間足は上向きを維持しており、反発を期待してポジションを維持する。 |
| 12/16 07:45 | ⚪ HOLD | 7,262,029 | 0.00 | 49,952.39 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近まで下落後、1時間足トレンドは上向きを維持しているため様子見。 |
| 12/16 07:44 | 🟢 BUY | 7,266,811 | 60.05 | 49,974.47 | 0.65 | [合議 2/2 BUY (3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] ボリンジャーバンド下限を下抜け、RSI低下後の短期的な売られ過ぎリバウンドを期待して押し目買い。 |
| 12/16 07:39 | ⚪ HOLD | 7,269,300 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近かつRSI低下中も、下落モメンタムが強く、様子見。 |
| 12/16 07:33 | ⚪ HOLD | 7,293,813 | 0.00 | 50,044.55 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] ボリンジャーバンド下限付近だが下落モメンタムが強く、様子見。 |
| 12/16 07:30 | ⚪ HOLD | 7,325,379 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDヒストグラムが負で上値が重く、方向感が明確でないため様子見。 |
| 12/16 07:26 | ⚪ HOLD | 7,333,333 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドだが、短期インジケーターが中立圏で方向感に欠けるため様子見。 |
| 12/16 07:21 | ⚪ HOLD | 7,314,394 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 15分足MACDはデッドクロス中で下向き圧力が残るため、様子見としてHOLDを選択。 |
| 12/16 07:15 | ⚪ HOLD | 7,306,587 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 15分足は弱気モメンタムとMACDデッドクロス継続中、ボリンジャー下限付近で様子見。 |
| 12/16 07:11 | ⚪ HOLD | 7,305,527 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] MACDのヒストグラムがマイナス圏で推移し下落モメンタム継続中のため様子見 |
| 12/16 07:06 | ⚪ HOLD | 7,308,241 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 15分足でMACDヒストグラムが弱含み、短期的調整中のため様子見とします。 |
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
