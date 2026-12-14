# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-15 08:29:57 JST` / 状態更新: `2026-12-15 08:28:26 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,765.38 円** |
| **損益（初期 50,000 円比）** | 📉 **-234.62 円（-0.47%）** |
| **最新 BTC/JPY 価格** | 7,393,923 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00672975 BTC |
| **平均取得単価** | 7,419,005 円 |
| **損切り / 利確ライン** | 7,225,000 円 / 7,475,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 3 / 2 / 621（監視ログ 26210 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/15 08:28 | ⚪ HOLD | 7,387,741 | 0.00 | 49,702.69 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域からやや反発し下ヒゲを形成。急落後の自律反発を期待しつつポジションを継続保有。 |
| 12/15 08:23 | ⚪ HOLD | 7,401,447 | 0.00 | 49,779.64 | 0.65 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 730万円の二番底から反発しSMA5を上抜け。1時間足は下降も売られ過ぎ水準からの自律反発継続を期待しホールド。 |
| 12/15 08:22 | ⚪ HOLD | 7,428,368 | 0.00 | 49,855.75 | 0.67 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下値から一時的な反発を見せているが上位足はダウントレンド継続中。ポジション保持して様子見。 |
| 12/15 08:21 | ⚪ HOLD | 7,378,302 | 0.00 | 49,650.73 | 0.67 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ水準で下落一服感。急落後の反発を期待してポジションを維持。 |
| 12/15 08:15 | ⚪ HOLD | 7,345,848 | 0.00 | 49,449.81 | 0.70 | [gemini-3.5-flash-lite] RSIが19.58と歴史的売られすぎ水準。ボリンジャー下限付近で急落が一服しており、反発を期待してポジションを維持する。 |
| 12/15 08:11 | ⚪ HOLD | 7,343,315 | 0.00 | 49,402.92 | 0.70 | [gemini-3.5-flash-lite] RSIが18.7と売られ過ぎですが、急落後の底固め局面のためポジションを維持します。 |
| 12/15 08:05 | ⚪ HOLD | 7,348,694 | 0.00 | 49,421.04 | 0.66 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ水準に達し急落後の底固め局面。安値更新は一時止まっており、現状は反発を期待してポジションを保有継続する。 |
| 12/15 08:01 | ⚪ HOLD | 7,320,001 | 0.00 | 49,257.62 | 0.65 | [gemini-3.5-flash-lite] RSIは極端な売られ過ぎ水準にあるが急落直後であり、安値圏での底固めを確認するためポジションを維持する。 |
| 12/15 07:59 | ⚪ HOLD | 7,330,868 | 0.00 | 49,329.69 | 0.61 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 15分足RSI16.5・1時間足RSI23.8と極端な売られ過ぎ水準に加え、出来高急増後の730万円での下ヒゲ反発を確認。底値売りを避け、ストップロス725万円を維持しつつ自律反発狙いでホールド。 |
| 12/15 07:56 | ⚪ HOLD | 7,304,379 | 0.00 | 49,161.23 | 0.62 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが極端な売られ過ぎ水準(15.4)に達し急落が進行中のため、底割れを警戒しつつ自律反発を待ちHOLD。 |
| 12/15 07:55 | ⚪ HOLD | 7,338,365 | 0.00 | 49,378.91 | 0.66 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash:HOLD, 3.5-flash-lite:HOLD)] 15分足RSIが16.94と極度の売られすぎ。725万円の損切りラインを維持し短期的反発を待つためHOLD。 |
| 12/15 07:51 | ⚪ HOLD | 7,365,142 | 0.00 | 49,520.61 | 0.67 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが18.6と歴史的売られすぎ水準だが急落直後のため、パニック売り後の自律反発を期待しつつ保有継続。 |
| 12/15 07:47 | ⚪ HOLD | 7,333,884 | 0.00 | 49,358.32 | 0.63 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが極端な売られ過ぎ水準(16)に達し急落中のため、パニック売りでの損切を避け一時的リバウンドを待ちます。 |
| 12/15 07:46 | ⚪ HOLD | 7,362,030 | 0.00 | 49,692.19 | 0.65 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash:HOLD)] 15分足RSI18.4・1時間足RSI25.2と極端な売られすぎ水準で気配値も反発中。損切り730万円を維持し戻りを待つ。 |
| 12/15 07:45 | ⚪ HOLD | 7,391,575 | 0.00 | 49,723.99 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(20.6)だが急落後の底固め中。パニック売りの損切りは避け自律反発を待つ。 |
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
