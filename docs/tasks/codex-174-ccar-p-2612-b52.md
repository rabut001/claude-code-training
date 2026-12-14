# codex-174：CCAR-P 2612 の問題を作る（b52：スキル 4.3）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.3-001` | `plan/d4/ccarp2612-og-4.3-001.json` | single | `it-ops` | `eval-results` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-4.3-002` | `plan/d4/ccarp2612-og-4.3-002.json` | single | `eng-platform` | `proposal` | `symptom` | 3 | `most-effective` |
| 3 | `ccarp2612-og-4.3-003` | `plan/d4/ccarp2612-og-4.3-003.json` | single | `knowledge-base` | `eval-results` | `symptom` | 3 | `most-effective` |
| 4 | `ccarp2612-og-4.3-004` | `plan/d4/ccarp2612-og-4.3-004.json` | single | `saas-tenant` | `process` | `direct` | 2 | `most-effective` |
| 5 | `ccarp2612-og-4.3-005` | `plan/d4/ccarp2612-og-4.3-005.json` | single | `retail` | `requirement` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.3 LLM-as-Judge Design and Bias` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **偏りの名前を問題文にも選択肢にも出しません**（position、verbosity、self-preference、drift など）。どの偏りかは、問題文の数字（順番を入れ替えたときの割合、長さごとの一致率、どのモデルが書いた答えか、判定役のモデルが変わった前後の一致率）だけで決まるようにします（G-4.3-a）。直し方は、効果で書きます（両方の順番で判定する、判定を変えてはいけないものを書いた採点基準、比べる候補とは別のモデルの判定役、人がラベルを付けた決まったセットで合わせ直す）（G-4.3-b）。
  - **数字で決まる問題です。** 計画の `situation` の数字は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかが書いてあります。
  - 4 と 5 は、同じ「判定役のモデルが変わった」状況の裏表です。4 は報告する割合が人の審査の見積もりとして使われること、5 は2つの版を比べるだけで3日後に決めることが、決め手です。2問の言い回しを似せすぎないようにします。
  - 1〜3 は `symptom` です。原因の偏りを問題文で言いません。
  - effort、思考の設定、モデル名、統計の名前、しきい値は出しません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.3-001` | | |
| 2 | `ccarp2612-og-4.3-002` | | |
| 3 | `ccarp2612-og-4.3-003` | | |
| 4 | `ccarp2612-og-4.3-004` | | |
| 5 | `ccarp2612-og-4.3-005` | | |
