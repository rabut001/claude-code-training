# codex-100：CCAR-P 2612 の問題を作る（b08：スキル 1.1）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.1-001` | `plan/d1/ccarp2612-og-1.1-001.json` | dropdown（5行） | `logistics` | `process` | `direct` | 2 | `actor` |
| 2 | `ccarp2612-og-1.1-002` | `plan/d1/ccarp2612-og-1.1-002.json` | single | `legal-compliance` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |
| 3 | `ccarp2612-og-1.1-003` | `plan/d1/ccarp2612-og-1.1-003.json` | single | `saas-tenant` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-1.1-004` | `plan/d1/ccarp2612-og-1.1-004.json` | single | `education` | `eval-results` | `symptom` | 3 | `most-effective` |
| 5 | `ccarp2612-og-1.1-005` | `plan/d1/ccarp2612-og-1.1-005.json` | single | `public-sector` | `adr` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.1 Task Delegation Between Claude and Humans` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 1 はドロップダウン（主体）です。作問ガイドの「4-6」に従い、答えの一覧の意味と事実を問題文の前半に短い文で書き、最後は決まった文（"For each task, select who should perform it."）にします。どの事実がどの行に効くかは書きません。行は受け持つ側の動詞で始めます。
  - 4 は `symptom` です。原因（試験官が Claude の提案に従っていること）を問題文に書かず、計画の数字だけを見せます。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。法令や規制の名前は書きません。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢は「打つ手；受け入れること」の形で、長さをそろえます。
  - 問題文は 110語までを目安にします。事実が多いときは、選択肢を退けるのに使わない言い回しを削ります。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.1-001` | | |
| 2 | `ccarp2612-og-1.1-002` | | |
| 3 | `ccarp2612-og-1.1-003` | | |
| 4 | `ccarp2612-og-1.1-004` | | |
| 5 | `ccarp2612-og-1.1-005` | | |
