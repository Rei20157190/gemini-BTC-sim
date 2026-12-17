# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 11:59:50 JST` / 状態更新: `2026-12-17 11:56:14 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,267.26 円** |
| **損益（初期 50,000 円比）** | 📉 **-732.74 円（-1.47%）** |
| **最新 BTC/JPY 価格** | 7,250,568 円 |
| **現金残高（JPY）** | 49,267.26 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 6 / 6 / 1240（監視ログ 41818 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 11:56 | ⚪ HOLD | 7,245,609 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドだが短期的には調整中。ボラティリティと手数料を考慮し様子見。 |
| 12/17 11:51 | ⚪ HOLD | 7,259,000 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近は小幅な調整局面のため、明確な押し目形成を待つため様子見します。 |
| 12/17 11:45 | ⚪ HOLD | 7,275,000 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが直近はボリンジャー上限からやや調整中で、コスト考慮し様子見。 |
| 12/17 11:44 | ⚪ HOLD | 7,305,910 | 0.00 | 49,267.26 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが70を超えて買われ過ぎ水準にあり、ボリンジャーバンドの上限に近づくため、新規買いは様子見。 |
| 12/17 11:43 | ⚪ HOLD | 7,272,358 | 0.00 | 49,267.26 | 0.60 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上値圏でのもみ合い中でRSIも高めなため、新規買いは見送って様子見する。 |
| 12/17 11:42 | ⚪ HOLD | 7,302,744 | 0.00 | 49,267.26 | 0.62 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが約70と買われすぎ圏にあり、ボリンジャーバンド上限近辺のため、新規買いは様子見します。 |
| 12/17 11:42 | ⚪ HOLD | 7,269,874 | 0.00 | 49,267.26 | 0.50 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 上位足は上昇トレンドですが、直近は高値圏で小動きとなっており、明確なエントリーシグナルを待つため様子見。 |
| 12/17 11:41 | ⚪ HOLD | 7,302,896 | 0.00 | 49,267.26 | 0.53 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが約70と買われすぎ圏に近く、ボリンジャーバンド上限近辺のため、新規の買いは見送り様子見。 |
| 12/17 11:41 | ⚪ HOLD | 7,274,914 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的にはボリンジャーバンド上限付近から調整中で様子見が妥当です。 |
| 12/17 11:36 | ⚪ HOLD | 7,264,845 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 1時間足は上昇トレンドですが、短期で上値が重くボリンジャー上限付近のため様子見。 |
| 12/17 11:30 | ⚪ HOLD | 7,255,556 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上値警戒感があるため様子見 |
| 12/17 11:26 | ⚪ HOLD | 7,265,000 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的にはボリンジャーバンド上限近辺から押し目形成中で様子見。 |
| 12/17 11:21 | ⚪ HOLD | 7,272,228 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的にはボリンジャーバンド上限近辺で推移しており過熱感があるため様子見します。 |
| 12/17 11:15 | ⚪ HOLD | 7,267,618 | 0.00 | 49,267.26 | 0.60 | [gemini-3.5-flash-lite] 1時間足上昇トレンドですが短期的には高値圏で小休止中。ボリンジャー上限近くでRSIも高めのため、新規エントリーは見送り様子見。 |
| 12/17 11:11 | ⚪ HOLD | 7,276,398 | 0.00 | 49,267.26 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが短期的にはボリンジャーバンド上限近辺で推移しており、現在のエントリーはリスク対リワードが不十分なため様子見。 |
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
