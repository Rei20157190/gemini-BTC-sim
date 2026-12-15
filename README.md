# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 00:30:41 JST` / 状態更新: `2026-12-16 00:30:39 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,044.55 円** |
| **損益（初期 50,000 円比）** | 📈 **+44.55 円（+0.09%）** |
| **最新 BTC/JPY 価格** | 7,274,769 円 |
| **現金残高（JPY）** | 50,044.55 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 4 / 4 / 792（監視ログ 30463 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 00:30 | ⚪ HOLD | 7,274,769 | 0.00 | 50,044.55 | 0.50 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落トレンド後のボリンジャーバンド下限付近での揉み合い。明確な反発シグナル確認まで様子見。 |
| 12/16 00:27 | ⚪ HOLD | 7,301,602 | 0.00 | 50,044.55 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落後のボリンジャーバンド下限付近での揉み合い。方向感が定まるまで様子見。 |
| 12/16 00:21 | ⚪ HOLD | 7,271,846 | 0.00 | 50,044.55 | 0.50 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落トレンド後のボリンジャーバンド下限付近で推移中。明確な反発シグナル確認まで様子見。 |
| 12/16 00:17 | ⚪ HOLD | 7,245,636 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近でRSIが低下しているが、下落モメンタムが強く、様子見とする。 |
| 12/15 23:59 | ⚪ HOLD | 7,297,955 | 0.00 | 50,044.55 | 0.72 | [合議 1/1 HOLD (Hydrogen:HOLD)] 1時間足は上昇傾向も直近15分足で出来高を伴う下落が継続中。MACD弱気かつ底打ち未確認のため反発待ちで様子見。 |
| 12/15 23:57 | ⚪ HOLD | 7,271,984 | 0.00 | 50,044.55 | 0.65 | [再エントリー待機(61s/900s)] [合議 1/1 BUY (3.5-flash-lite:BUY)] ボリンジャーバンド下限付近かつRSI40前後の売られ過ぎ局面であり、一時的な下落後のバウンスを狙う。 |
| 12/15 23:56 | 🔴 SELL | 7,298,176 | 60.13 | 50,044.55 | 1.00 | [自動損切り] 売気配(7299636円) <= 損切りライン(7302903円) |
| 12/15 23:55 | ⚪ HOLD | 7,318,616 | 0.00 | 50,212.11 | 0.65 | [合議 2/2 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落後のボリンジャーバンド下限付近での揉み合い。上位足はUPTREND維持のため一旦HOLD。 |
| 12/15 23:52 | ⚪ HOLD | 7,348,110 | 0.00 | 50,380.25 | 0.65 | [合議 1/1 HOLD (3.5-flash-lite:HOLD)] 下落から直近足でやや持ち直しているがボラティリティが高いため、ポジションを維持して様子見する。 |
| 12/15 23:51 | ⚪ HOLD | 7,318,120 | 0.00 | 50,205.87 | 0.65 | [gemini-3.5-flash-lite] 下落後のボリンジャーバンド下限付近での推移。上位足トレンドは上向きのため、様子見を継続する。 |
| 12/15 23:45 | ⚪ HOLD | 7,308,990 | 0.00 | 50,144.47 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限近くまで急落も、1時間足は上昇トレンドを維持。利益圏内であり様子見。 |
| 12/15 23:44 | ⚪ HOLD | 7,290,629 | 0.00 | 50,102.41 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限近くまで急落も、1時間足トレンドは上昇中で、下値模索から反発の余地を見てポジションを維持。 |
| 12/15 23:39 | 🟢 BUY | 7,272,322 | 59.98 | 49,913.90 | 0.65 | [合議 2/2 BUY (3.5-flash-lite:BUY, 3.5-flash-lite:BUY)] ボリンジャーバンド下限付近まで急落しRSIも売られ過ぎ水準のため、短期的反発を狙って打診買い。 |
| 12/15 23:34 | ⚪ HOLD | 7,277,712 | 0.00 | 49,987.16 | 0.55 | [合議 2/3 HOLD (3.5-flash-lite:BUY, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 下落トレンドが急激に進みボリンジャーバンド下限付近に到達しているが、底打ちの確認が未だ不十分なため様子見。 |
| 12/15 23:32 | ⚪ HOLD | 7,304,812 | 0.00 | 49,987.16 | 0.52 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足は上昇基調だが、15分足で直近急落中。MACD悪化や弱気ニュースもあり、下限(726万円付近)での下げ止まり確認まで待機。 |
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
