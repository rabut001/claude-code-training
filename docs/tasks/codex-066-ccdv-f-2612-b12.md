# codex-066：CCDV-F 2612 の問題を作る（b12：スキル 4.2 の9問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b11（4.1）は9問とも合格しました。計画の誤りの選択肢にだけあった数字を一般化してくれたのは良い判断でした。b12 は、スキル 4.2（Failure-Mode Diagnosis）の9問です。トレースや再現から失敗の種類を見分け、原因がアプリ側（送ったもの、受け取り方、ツールの処理）かモデルの出力かを切り分け、症状ではなく原因に効く直し方を選ぶ力を問います。

- **誤りの選択肢は、別の問題文なら正解になるものです。** 欠点は選択肢の文に書かず、問題文の事実（記録された要求の中身、`stop_reason`、ツールの処理のコード）で決まるようにします。
- **正解の選択肢にだけ根拠を書きません。問題文の細部を、正解の選択肢にだけ並べません。**
- 誤りの選択肢を退ける事実が問題文にないときは、作らずに作業メモに書いてください。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-4.2-001` | `plan/d4/ccdvf2612-og-4.2-001.json` | `doc-review` | `request` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-4.2-002` | `plan/d4/ccdvf2612-og-4.2-002.json` | `support-chat` | `request` | `symptom` | 3 | `root-cause` |
| 3 | `ccdvf2612-og-4.2-003` | `plan/d4/ccdvf2612-og-4.2-003.json` | `data-pipeline` | `request` | `knowledge` | 3 | `most-effective` |
| 4 | `ccdvf2612-og-4.2-004` | `plan/d4/ccdvf2612-og-4.2-004.json` | `ci-automation` | `prompt` | `symptom` | 2 | `most-effective` |
| 5 | `ccdvf2612-og-4.2-005` | `plan/d4/ccdvf2612-og-4.2-005.json` | `knowledge-assistant` | `config` | `symptom` | 3 | `most-effective` |
| 6 | `ccdvf2612-og-4.2-006` | `plan/d4/ccdvf2612-og-4.2-006.json` | `ops-agent` | `code` | `symptom` | 2 | `most-effective` |
| 7 | `ccdvf2612-og-4.2-007` | `plan/d4/ccdvf2612-og-4.2-007.json` | `support-chat` | `eval-results` | `symptom` | 2 | `most-effective` |
| 8 | `ccdvf2612-og-4.2-008` | `plan/d4/ccdvf2612-og-4.2-008.json` | `saas-feature` | `code` | `symptom` | 3 | `root-cause` |
| 9 | `ccdvf2612-og-4.2-009` | `plan/d4/ccdvf2612-og-4.2-009.json` | `health-notes` | `tool-def` | `symptom` | 3 | `most-effective` |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 置き場所：`data/questions/ccdv-f-2612/d4/`。どれも1つ選ぶ問題で、`subdomain` は `4.2 Failure-Mode Diagnosis` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/4.2.md`
- 正解の位置（a〜d）は、9問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **9問とも、原因を問題文に書きません。** 判断の材料（記録された要求、応答の `stop_reason`、ツールの処理のコード、再現の結果）を見せます（G-4.2-a・b）。「hallucination」「context rot」などの名前だけの選択肢にしません。選択肢は「原因と直し方」で書きます。
  - temperature などのサンプリングの設定を下げる選択肢は作りません（G-4.2-c）。ツールの強制（`tool_choice` の `any`・`tool`）の選択肢も作りません（G-2.1-e・G-4.2-d）。
  - モデル名を書きません。分類器による拒否（3・9）は、`stop_reason: "refusal"` と `stop_details` を見せ、どのモデルに分類器があるかを覚えていないと解けない形にしません（G-4.2-e）。
  - 2 は、記録された要求に最初のメッセージが入っていることを、問題文ではっきり見せます（2.1 の「最新のメッセージしか送らない」と区別するため）。
  - 1 の 12,000 トークンは状況の説明で、判断のしきい値にしません（G-4.2-f）。
  - 5 は「effort の設定を low にした」と書き、effort の値の名前や、どのモデルが effort を受け付けるかで正誤が決まらないようにします。

## 作業メモ（Codex が書く）
