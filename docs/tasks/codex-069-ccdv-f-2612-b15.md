# codex-069：CCDV-F 2612 の問題を作る（b15：スキル 5.3 の8問と、5.2-007 の作り直し）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b15 は、スキル 5.3（Cost Diagnosis and Optimization）の8問です。使用量や費用のデータから費用を大きくしている要因を見つけ、それに効く最適化（prompt caching のブレークポイントの置き方、Message Batches、トークンの上限）を選び、効果を見積もる力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- 誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください。

## やること

**最初に `ccdvf2612-og-5.2-007` を作ります。** b14 で見送った問題です。数字の食い違いの指摘は正しかったので、計画を直しました（費用は約4%増、入力と出力のトークンはどちらも約30%増。0.8 × 1.3 ≒ 1.04）。計画 `plan/d5/ccdvf2612-og-5.2-007.json`、現場 `health-notes`、材料 `usage-data`、型 `symptom`、難しさ 3、問い方 `root-cause`、`subdomain` は `5.2 Model Tier Selection and Release Planning`。作り方は b14 の指示書（`codex-068`）に従い、作業メモは b14 の指示書の 007 の行を「作問済み」に直します。そのあとで、次の8問を作ります。

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-5.3-001` | `plan/d5/ccdvf2612-og-5.3-001.json` | `saas-feature` | `code` | `symptom` | 3 | `root-cause` |
| 2 | `ccdvf2612-og-5.3-002` | `plan/d5/ccdvf2612-og-5.3-002.json` | `support-chat` | `usage-data` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-5.3-003` | `plan/d5/ccdvf2612-og-5.3-003.json` | `knowledge-assistant` | `request` | `direct` | 3 | `best-approach` |
| 4 | `ccdvf2612-og-5.3-004` | `plan/d5/ccdvf2612-og-5.3-004.json` | `health-notes` | `code` | `symptom` | 3 | `most-effective` |
| 5 | `ccdvf2612-og-5.3-005` | `plan/d5/ccdvf2612-og-5.3-005.json` | `doc-review` | `usage-data` | `direct` | 3 | `best-approach` |
| 6 | `ccdvf2612-og-5.3-006` | `plan/d5/ccdvf2612-og-5.3-006.json` | `data-pipeline` | `request` | `direct` | 3 | `best-approach` |
| 7 | `ccdvf2612-og-5.3-007` | `plan/d5/ccdvf2612-og-5.3-007.json` | `fintech-ops` | `code` | `knowledge` | 3 | `root-cause` |
| 8 | `ccdvf2612-og-5.3-008` | `plan/d5/ccdvf2612-og-5.3-008.json` | `coding-agent` | `usage-data` | `symptom` | 3 | `most-effective` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d5/`。どれも1つ選ぶ問題で、`subdomain` は `5.3 Cost Diagnosis and Optimization` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/5.3.md`
- 正解の位置（a〜d）は、8問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **答えに要る料金の倍率、キャッシュの有効期間、トークン数は、すべて問題文に書きます**（G-5.3-b・d）。モデルの名前や、覚えていないと解けない既定値に頼りません。
  - 選択肢は、ブレークポイントを「どこに置くか」で書きます。「layered」「rolling」などの名前だけの選択肢にしません（G-5.3-a）。
  - 試験ガイドのサンプル問題 Q2（静的なシステムプロンプトとツール、顧客ごとの文書、質問、質問のあとに1つのブレークポイント）と同じ構成にせず、「有効期間を延ばす／小さい階層にする／プロンプトを短くする」の3つを組で使いません。
  - 5 の計算は、問題文の数字だけで解けるようにします（1回の書き込み＋11回の読み込み ≒ 211,500 と、12回の全量 1,080,000 → 約80%減）。4つの選択肢は、どれも「何をするか」と「入力の費用への効果」を同じ形で書きます。
  - 6 は、キャッシュの的中率の範囲や、事前に温める手順で正誤が決まらないようにします（G-5.3-f）。
  - 8 では、メッセージごとの effort や、会話の途中に足すシステムのメッセージを選択肢にしません（G-5.3-e）。どのモデルでツールやシステムのキャッシュまで無効になるかも書きません。
  - サンプリングの設定の選択肢は作りません（G-5.1-a）。

## 作業メモ（Codex が書く）

- 前提確認：指定 worktree・`content/ccdv-f-2612-author` で未コミットの変更がないことを確認し、`app/ccdv-f-2612-batches` を取り込んだ。
- 再開位置：5.2-007 から順に作問する。コミット済みの問題は飛ばし、未コミットの問題ファイルは書きかけとして扱う。この指示書の状態・作業メモの変更は本作業によるもの。

| 順 | 問題ID | 状態 | メモ |
|---|---|---|---|
| 先行 | `ccdvf2612-og-5.2-007` | 作問済み | 修正版の4%増・両トークン約30%増を使用。0.8 × 1.3 = 1.04 を解説に記載。b14 の007の行も更新。3つの指定検証に合格し、新規警告なし。 |
| 1 | `ccdvf2612-og-5.3-001` | 作問済み | set からのツール配列生成コード、18,000トークンの書き込みとほぼゼロの読み込み、秒間隔・5分の寿命・最小長超過を記載。3検証合格、新規警告なし。 |
| 2 | `ccdvf2612-og-5.3-002` | 作問済み | 10〜20分の返信間隔、5分／1時間と1.25×／2×の書込料金、0.1×の読込料金を提示。自動キャッシュの誤答も既定の寿命と明示。3検証合格、新規警告なし。 |

