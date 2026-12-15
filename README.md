# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 05:15:21 JST` / 状態更新: `2026-12-16 05:11:52 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **50,044.55 円** |
| **損益（初期 50,000 円比）** | 📈 **+44.55 円（+0.09%）** |
| **最新 BTC/JPY 価格** | 7,335,976 円 |
| **現金残高（JPY）** | 50,044.55 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 4 / 4 / 855（監視ログ 32011 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 05:11 | ⚪ HOLD | 7,341,472 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 短期的な値動きが方向感を欠いており、ボラティリティと手数料を考慮して様子見。 |
| 12/16 05:06 | ⚪ HOLD | 7,358,082 | 0.00 | 50,044.55 | 0.40 | [gemini-3.5-flash-lite] 高値圏での保ち合い。明確な優位性が見当たらないため、ポジションを持たず様子見。 |
| 12/16 05:01 | ⚪ HOLD | 7,364,415 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 上位足は上昇トレンドですが、短期的にはボリンジャーバンドの上限近辺で推移しており、新規エントリーは見送ります。 |
| 12/16 04:56 | ⚪ HOLD | 7,355,698 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 市場は揉み合い中で明確な方向感に欠けるため、様子見を継続する。 |
| 12/16 04:51 | ⚪ HOLD | 7,360,997 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移し方向感が定まらないため、様子見します。 |
| 12/16 04:46 | ⚪ HOLD | 7,368,081 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] 相場はボリンジャーバンドの上限近辺で推移しており、上位足は方向感に欠けるため様子見。 |
| 12/16 04:41 | ⚪ HOLD | 7,376,100 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に近づいており、往復コストを考慮すると新規買いの旨味が薄いため様子見。 |
| 12/16 04:36 | ⚪ HOLD | 7,372,256 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移しており、上位足が横ばいのため、ブレイクを待つため様子見。 |
| 12/16 04:31 | ⚪ HOLD | 7,389,204 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限に接近し買われすぎの懸念があるため、一旦様子見。 |
| 12/16 04:26 | ⚪ HOLD | 7,385,807 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限を超えており、高値警戒感があるため様子見とする。 |
| 12/16 04:20 | ⚪ HOLD | 7,374,934 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近で推移しており、上位足がレンジのため様子見。 |
| 12/16 04:15 | ⚪ HOLD | 7,363,013 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド上限付近で推移しており、新規買いにはリスクが高いため様子見。 |
| 12/16 04:11 | ⚪ HOLD | 7,363,013 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限に近づいており過熱感があるため、押し目や明確な方向性が出るまで様子見。 |
| 12/16 04:06 | ⚪ HOLD | 7,348,178 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移しており、上位足はレンジ相場。新規買いは見送り様子見。 |
| 12/16 04:01 | ⚪ HOLD | 7,342,304 | 0.00 | 50,044.55 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンドの上限付近で推移しており、直近の急騰後のモメンタム確認のため様子見。 |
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
