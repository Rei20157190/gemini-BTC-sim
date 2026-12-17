# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-17 18:45:04 JST` / 状態更新: `2026-12-17 18:41:28 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,899.25 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,100.75 円（-2.20%）** |
| **最新 BTC/JPY 価格** | 7,285,837 円 |
| **現金残高（JPY）** | 48,899.25 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 7 / 7 / 1321（監視ログ 44014 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/17 18:41 | ⚪ HOLD | 7,289,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 1時間足の上昇トレンド継続も15分足で調整中。ボリンジャーバンド下限付近かつ方向性を見極めるため様子見。 |
| 12/17 18:36 | ⚪ HOLD | 7,288,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足の短期下落トレンドからボリンジャー下限付近で反発を試みるも、明確な買いシグナルが出るまで様子見。 |
| 12/17 18:31 | ⚪ HOLD | 7,288,545 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 15分足でボリンジャー下限付近から反発の兆しがあるが、MACDヒストグラムがマイナス圏で方向感が定まらないため様子見。 |
| 12/17 18:26 | ⚪ HOLD | 7,273,965 | 0.00 | 48,899.25 | 0.45 | [gemini-3.5-flash-lite] 15分足でボリンジャー下限付近にありつつも下落モメンタム継続中のため様子見 |
| 12/17 18:20 | ⚪ HOLD | 7,280,888 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 下位足でボリンジャーバンド下限付近かつモメンタムが弱く、明確な底打ちシグナルを待つため様子見。 |
| 12/17 18:15 | ⚪ HOLD | 7,272,381 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。上位足は上昇トレンドだが短期的下落が続いており、様子見。 |
| 12/17 18:11 | ⚪ HOLD | 7,280,000 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。方向感が曖昧なため様子見。 |
| 12/17 18:06 | ⚪ HOLD | 7,285,759 | 0.00 | 48,899.25 | 0.50 | [gemini-3.5-flash-lite] 下位足でボリンジャーバンド下限付近に位置するが、MACDやモメンタムの弱さから様子見。 |
| 12/17 18:01 | ⚪ HOLD | 7,276,036 | 0.00 | 48,899.25 | 0.60 | [gemini-3.5-flash-lite] 下落モメンタムが強くボリンジャーバンド下限付近ですが、上位足トレンドは上向きのため様子見。 |
| 12/17 17:59 | 🔴 SELL | 7,277,890 | 58.75 | 48,899.25 | 1.00 | [自動損切り] 売気配(7279346円) <= 損切りライン(7280000円) |
| 12/17 17:56 | ⚪ HOLD | 7,307,411 | 0.00 | 49,196.92 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド中であり、現在の含み損は微小でボリンジャーバンド中央付近で推移しているため、ポジションを維持して様子見する。 |
| 12/17 17:51 | ⚪ HOLD | 7,321,000 | 0.00 | 49,241.27 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンド維持。価格はSMA20とボリンジャーバンド中央付近で推移しておりホールドが妥当。 |
| 12/17 17:45 | ⚪ HOLD | 7,336,455 | 0.00 | 49,342.39 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド上限近辺で推移し利益が出ているためホールドして様子を見る。 |
| 12/17 17:41 | ⚪ HOLD | 7,325,000 | 0.00 | 49,276.60 | 0.70 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。ボリンジャーバンド内に収まっており、ポジションを継続して様子見します。 |
| 12/17 17:36 | ⚪ HOLD | 7,322,553 | 0.00 | 49,315.92 | 0.65 | [gemini-3.5-flash-lite] 上位足は上昇トレンドを維持。直近の調整局面ですがサポート付近で推移しており、保有を継続して様子見します。 |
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
