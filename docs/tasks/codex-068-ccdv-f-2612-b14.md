# codex-068：CCDV-F 2612 の問題を作る（b14：スキル 5.2 の7問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b14 は、スキル 5.2（Model Tier Selection and Release Planning）の7問です。品質・待ち時間・費用の要件と、外せない制約（待ち時間の上限、精度の下限、予算）に照らしてモデルの階層を選び、その根拠を自分たちのデータでの評価で示し、新しいモデルへの切り替えを回帰評価で計画する力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- 誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-5.2-001` | `plan/d5/ccdvf2612-og-5.2-001.json` | `support-chat` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccdvf2612-og-5.2-002` | `plan/d5/ccdvf2612-og-5.2-002.json` | `saas-feature` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccdvf2612-og-5.2-003` | `plan/d5/ccdvf2612-og-5.2-003.json` | `doc-review` | `requirement` | `direct` | 2 | `best-approach` |
| 4 | `ccdvf2612-og-5.2-004` | `plan/d5/ccdvf2612-og-5.2-004.json` | `data-pipeline` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 5 | `ccdvf2612-og-5.2-005` | `plan/d5/ccdvf2612-og-5.2-005.json` | `ci-automation` | `requirement` | `direct` | 2 | `best-approach` |
| 6 | `ccdvf2612-og-5.2-006` | `plan/d5/ccdvf2612-og-5.2-006.json` | `ops-agent` | `prompt` | `symptom` | 3 | `most-effective` |
| 7 | `ccdvf2612-og-5.2-007` | `plan/d5/ccdvf2612-og-5.2-007.json` | `health-notes` | `usage-data` | `symptom` | 3 | `root-cause` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d5/`。どれも1つ選ぶ問題で、`subdomain` は `5.2 Model Tier Selection and Release Planning` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/5.2.md`
- 正解の位置（a〜d）は、7問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **モデルの階層は相対的な言い方だけで書きます**（「小さく速く安い階層」「より高性能な階層」）。モデルの名前・ID・価格・日付・ベンチマークの点数は書きません。答えに要る数字は、すべて問題文に書きます（G-5.2-a・b）。
  - 「usage tier」や「Priority Tier」は選択肢にしません（G-5.2-a）。fast mode も選択肢にしません（G-5.2-d）。
  - effort は、階層を変える代わりの手段としてだけ出します。effort の値の名前は書きません（G-5.2-d。effort の仕組みは 5.1）。
  - 正解が「キャッシュ」や「バッチ」になる問題にしません（それは 5.3）。2 のバッチの選択肢は、利用者が待っているという事実で退けます。
  - 1 と 2 は、計画の数字（待ち時間、精度、費用）をそのまま使い、どの選択肢も問題文の数字で決まるようにします。
  - 5 は、試験ガイドのサンプル問題（CCDV-P の Q1・Q2）と同じ切り口にしません。別名（alias）の選択肢も作りません。
  - 6 のプロンプト（「ALWAYS use your tools aggressively. If in doubt, act.」）は、問題文にそのまま見せます。どのモデルが過剰にツールを使うかは書きません（G-5.2-e）。
  - 7 の数字（約30%、15%、8%、20%）は問題文に書きます。30% を覚えていないと解けない形にしません。

## 作業メモ（Codex が書く）

