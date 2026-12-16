# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 02:15:12 JST` / 状態更新: `2026-12-17 02:10:45 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,662.05 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,337.95 円（-2.68%）** |
| **最新 BTC/JPY 価格** | 6,969,654 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00698199 BTC |
| **平均取得単価** | 6,963,291 円 |
| **損切り / 利確ライン** | 6,840,000 円 / 7,080,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 6 / 5 / 1112（監視ログ 38614 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 02:10 | ⚪ HOLD | 6,977,256 | 0.00 | 48,689.88 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落トレンド中ですが、直近で小さな反発が見られ小幅な含み益中です。トレンドの継続を慎重に見極めるためHOLDします。 |
| 12/17 02:06 | ⚪ HOLD | 6,950,944 | 0.00 | 48,525.78 | 0.65 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足共にRSI30前後の売られ過ぎ水準で690万円の節目から反発中。含み損は軽微なため既存のSL/TPを維持し反発を待つ。 |
| 12/17 02:02 | ⚪ HOLD | 6,976,106 | 0.00 | 48,702.55 | 0.60 | [gemini-3.5-flash-lite] 1h足は下落トレンドだが直近で反発の兆し。含み益維持のためポジションをホールドする。 |
| 12/17 01:56 | ⚪ HOLD | 6,945,072 | 0.00 | 48,508.09 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域ですが、下落トレンド継続中。ポジションを維持して反発を待ちます。 |
| 12/17 01:51 | ⚪ HOLD | 6,960,000 | 0.00 | 48,626.60 | 0.63 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足・15分足ともRSI30付近の売られすぎ水準で690万円の支持線から反発中。買値付近で撤退理由がなく、既存のSL/TPを維持し自律反発を待つ。 |
| 12/17 01:45 | ⚪ HOLD | 6,932,161 | 0.00 | 48,330.12 | 0.65 | [gemini-3.5-flash-lite] RSIが売られすぎ圏ですが、上位足はダウントrendsのためポジションを維持して様子見します。 |
| 12/17 01:44 | ⚪ HOLD | 6,939,898 | 0.00 | 48,454.29 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが下落トレンド継続中。現状はポジションを維持し様子見します。 |
| 12/17 01:38 | ⚪ HOLD | 6,910,300 | 0.00 | 48,253.73 | 0.60 | [gemini-3.5-flash-lite] RSIは極度の売られすぎ領域ですがダウントレンド継続中。ポジション保持して様子見。 |
| 12/17 01:33 | ⚪ HOLD | 6,916,951 | 0.00 | 48,294.08 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ領域だが下落トレンドが継続中。底固めを確認するため一旦継続保有。 |
| 12/17 01:18 | ⚪ HOLD | 6,951,664 | 0.00 | 48,490.00 | 0.63 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ領域(25付近)にあり下落が一段落する可能性があるため、ポジションを維持して様子見する。 |
| 12/17 01:15 | ⚪ HOLD | 6,924,977 | 0.00 | 48,350.12 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域（20付近）にあり、ボリンジャー下限付近での自律反発を狙ってホールド。 |
| 12/17 01:13 | ⚪ HOLD | 6,943,002 | 0.00 | 48,475.96 | 0.70 | [gemini-3.5-flash-lite] RSIが売られすぎ圏（22.4）でボリンジャーバンド下限付近にあり、過度な下落の反発を狙うためHOLD。 |
| 12/17 01:08 | ⚪ HOLD | 6,943,766 | 0.00 | 48,462.24 | 0.65 | [gemini-3.5-flash-lite] RSIが売られすぎ圏（22.5）にありボリンジャー下限付近ですが、ダウントレンド継続中のためHOLD。 |
| 12/17 01:02 | ⚪ HOLD | 6,939,441 | 0.00 | 48,466.98 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが、下落トレンド継続中。ボリンジャー下限付近のため一旦HOLDして反発を待ちます。 |
| 12/17 00:57 | ⚪ HOLD | 6,939,145 | 0.00 | 48,463.86 | 0.65 | [合議 1/1 HOLD (Hydrogen:HOLD)] 15分足RSI21.7・1時間足RSI28.1と売られ過ぎ水準でBB下限付近。下値模索も自律反発余地があり損切り684万円を維持してホールド。 |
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
