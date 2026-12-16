# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 09:15:21 JST` / 状態更新: `2026-12-16 09:11:40 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **49,140.96 円** |
| **損益（初期 50,000 円比）** | 📉 **-859.04 円（-1.72%）** |
| **最新 BTC/JPY 価格** | 7,145,993 円 |
| **現金残高（JPY）** | 0.00 円 |
| **BTC 保有量** | 0.00687846 BTC |
| **平均取得単価** | 7,275,542 円 |
| **損切り / 利確ライン** | 7,050,000 円 / 7,350,000 円 |
| **判定回数（BUY / SELL / HOLD）** | 5 / 4 / 906（監視ログ 33367 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 09:11 | ⚪ HOLD | 7,148,305 | 0.00 | 49,174.21 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ圏(27.5)に達しボリンジャー下限に張り付いているため、下落一服後の自律反発を期待して保有を継続。 |
| 12/16 09:06 | ⚪ HOLD | 7,168,872 | 0.00 | 49,310.80 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準に接近しボリンジャー下限付近のため反発を期待しつつ、現状はHOLDで様子見。 |
| 12/16 09:01 | ⚪ HOLD | 7,158,214 | 0.00 | 49,235.38 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(28.4)かつボリンジャーバンド下限付近に位置しており、下値での一時的な反発を期待してポジションを保有継続する。 |
| 12/16 08:56 | ⚪ HOLD | 7,170,000 | 0.00 | 49,338.77 | 0.60 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(29.5)だが、下落トレンド継続中のため一旦ホールドして反発を待つ。 |
| 12/16 08:50 | ⚪ HOLD | 7,148,186 | 0.00 | 49,153.91 | 0.64 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ領域ですが、下落トレンド継続中で安値圏での保ち合い。一旦ホールドして反発を待ちます。 |
| 12/16 08:45 | ⚪ HOLD | 7,177,364 | 0.00 | 49,359.98 | 0.65 | [gemini-3.5-flash-lite] RSIは売られ過ぎ水準(30付近)に達しており、下値余地が限定的なため保有を継続して反発を待つ。 |
| 12/16 08:42 | ⚪ HOLD | 7,171,513 | 0.00 | 49,327.27 | 0.60 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域ですが、下落圧力が強くバンドウォーク中。底打ちの確認を待つためHOLDします。 |
| 12/16 08:37 | ⚪ HOLD | 7,151,527 | 0.00 | 49,190.48 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域（27）にあり、ボリンジャー下限を下回る急落後。モメンタムの底打ちを待ち、安易な損切りは避ける。 |
| 12/16 08:31 | ⚪ HOLD | 7,151,507 | 0.00 | 49,191.35 | 0.65 | [合議 2/2 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD)] 15分足RSI28.4・BB下限割れで売られ過ぎ水準。1時間足は横ばいでSL(710万円)未到達のため反発待ちでHOLD。 |
| 12/16 08:31 | ⚪ HOLD | 7,177,477 | 0.00 | 49,337.27 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ水準(29.9)に低下しボリンジャー下限を下回る反発期待局面のため、ポジションを維持する。 |
| 12/16 08:29 | ⚪ HOLD | 7,179,828 | 0.00 | 49,384.88 | 0.65 | [gemini-3.5-flash-lite] RSIが売られ過ぎ領域(29.9)に低下し下落圧力は強いが、ボリンジャー下限を下抜けて反発期待もあるためHOLD。 |
| 12/16 08:24 | ⚪ HOLD | 7,188,416 | 0.00 | 49,398.14 | 0.65 | [gemini-3.5-flash-lite] 15分足RSIが売られ過ぎ水準(30付近)に接近中。上位足は上昇トレンドのため、パニック売りでの損切りを避けホールドして反発を待つ。 |
| 12/16 08:19 | ⚪ HOLD | 7,193,093 | 0.00 | 49,476.78 | 0.62 | [合議 3/3 HOLD (3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] RSIが売られ過ぎ水準に接近中で下落圧力が継続しているが、上位足の上昇トレンドを考慮しポジションを維持する。 |
| 12/16 08:15 | ⚪ HOLD | 7,239,699 | 0.00 | 49,785.69 | 0.60 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。1時間足トレンドは上向きのため、目立った下落継続を確認するまでホールド。 |
| 12/16 08:11 | ⚪ HOLD | 7,255,882 | 0.00 | 49,937.70 | 0.65 | [gemini-3.5-flash-lite] ボリンジャーバンド下限付近で推移。1時間足は上昇トレンドのため現ポジションを維持。 |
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
