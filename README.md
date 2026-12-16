# crypto_sim (bitbank + Gemini API 仮想売買シミュレーター)

<!-- DASHBOARD:START -->
## 📊 ライブ・シミュレーション ダッシュボード

最終ダッシュボード更新: `2026-12-16 22:44:59 JST` / 状態更新: `2026-12-16 22:41:18 JST`

| 項目 | 値 |
| :--- | ---: |
| **総評価額（現在）** | **48,617.59 円** |
| **損益（初期 50,000 円比）** | 📉 **-1,382.41 円（-2.76%）** |
| **最新 BTC/JPY 価格** | 7,097,390 円 |
| **現金残高（JPY）** | 48,617.59 円 |
| **BTC 保有量** | 0.00000000 BTC |
| **平均取得単価** | - |
| **損切り / 利確ライン** | - / - |
| **判定回数（BUY / SELL / HOLD）** | 5 / 5 / 1074（監視ログ 37639 件） |

### 📈 価格・総評価額推移グラフ

![BTC/JPY & Equity Chart](./chart.png)

### 🧾 直近の Gemini 売買判定ログ（最新15件）

| 時刻 (JST) | 判定 | 価格 (円) | 手数料 (円) | 総評価額 (円) | 信頼度 | 理由 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 12/16 22:41 | ⚪ HOLD | 7,090,752 | 0.00 | 48,617.59 | 0.67 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドで15分足も下髭なく安値引けし下落継続中。RSIは38台で反発の兆候も乏しく、弱気なニュース環境下で取引コスト約0.28%に見合う期待値がないため様子見。 |
| 12/16 22:36 | ⚪ HOLD | 7,115,755 | 0.00 | 48,617.59 | 0.65 | [gemini-3.5-flash-lite] 上位足がダウントレンドで直近も下落優勢のため、無りな新規買いは控え様子見。 |
| 12/16 22:31 | ⚪ HOLD | 7,116,431 | 0.00 | 48,617.59 | 0.00 | [gemini-3.5-flash-lite] 上位足はダウントレンドで上値が重く、明確な反転シグナルがないため様子見します。 |
| 12/16 22:26 | ⚪ HOLD | 7,108,758 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足がダウントレンドであり、下落圧力が強いため様子見を継続する。 |
| 12/16 22:21 | ⚪ HOLD | 7,106,626 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド中で直近安値テストの可能性があり、様子見する。 |
| 12/16 22:15 | ⚪ HOLD | 7,112,295 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中でマクロ懸念も強く、明確な底打ちサインが出るまで様子見する。 |
| 12/16 22:12 | ⚪ HOLD | 7,125,989 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンドでマクロ環境も警戒感があり、明確な底打ちサインが出るまでは様子見。 |
| 12/16 22:07 | ⚪ HOLD | 7,134,769 | 0.00 | 48,617.59 | 0.63 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドかつ15分足も720万円付近で反落。弱気ニュースも多く、売買コストに見合う反発優位性がないため様子見。 |
| 12/16 22:05 | ⚪ HOLD | 7,164,267 | 0.00 | 48,617.59 | 0.70 | [gemini-3.5-flash] 1時間足が下降トレンド中であり、15分足の出来高も薄いため静観。上位足の戻り売り圧力に警戒し様子見。 |
| 12/16 21:56 | ⚪ HOLD | 7,157,843 | 0.00 | 48,617.59 | 0.60 | [gemini-3.5-flash-lite] 上位足はダウントレンド継続中で、方向感が定まらないため様子見。 |
| 12/16 21:50 | ⚪ HOLD | 7,153,753 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントendでマクロ懸念も残るため、様子見を継続する。 |
| 12/16 21:45 | ⚪ HOLD | 7,167,898 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足はダウントレンド中でマクロ指標に警戒感があり、様子見が賢明。 |
| 12/16 21:41 | ⚪ HOLD | 7,170,116 | 0.00 | 48,617.59 | 0.50 | [gemini-3.5-flash-lite] 上位足がダウントレンドでマクロ環境の懸念もあり、短期的な上昇はあるが様子見とする。 |
| 12/16 21:35 | ⚪ HOLD | 7,167,274 | 0.00 | 48,617.59 | 0.57 | [合議 3/3 HOLD (Hydrogen:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 1時間足が下降トレンドかつ弱気ニュースが継続。15分足は出来高減(0.48倍)で上ヒゲ出現のため見送り。 |
| 12/16 21:33 | ⚪ HOLD | 7,194,732 | 0.00 | 48,617.59 | 0.58 | [合議 3/3 HOLD (3.5-flash:HOLD, 3.5-flash-lite:HOLD, 3.5-flash-lite:HOLD)] 15分足は反発中だが1時間足は下降トレンドで、723万円付近の上値抵抗が近くリスクリワードが低いため見送り。 |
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
