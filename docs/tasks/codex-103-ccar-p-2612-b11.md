# codex-103：CCAR-P 2612 の問題を作る（b11：スキル 1.4）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.4-001` | `plan/d1/ccarp2612-og-1.4-001.json` | single | `legal-compliance` | `trace` | `symptom` | 3 | `root-cause` |
| 2 | `ccarp2612-og-1.4-002` | `plan/d1/ccarp2612-og-1.4-002.json` | single | `healthcare` | `trace` | `symptom` | 2 | `root-cause` |
| 3 | `ccarp2612-og-1.4-003` | `plan/d1/ccarp2612-og-1.4-003.json` | single | `retail` | `architecture` | `symptom` | 3 | `fails-first` |
| 4 | `ccarp2612-og-1.4-004` | `plan/d1/ccarp2612-og-1.4-004.json` | single | `fin-services` | `incident` | `tradeoff` | 2 | `best-approach` |
| 5 | `ccarp2612-og-1.4-005` | `plan/d1/ccarp2612-og-1.4-005.json` | single | `saas-tenant` | `proposal` | `tradeoff` | 3 | `best-approach` |
| 6 | `ccarp2612-og-1.4-006` | `plan/d1/ccarp2612-og-1.4-006.json` | single | `knowledge-base` | `handoff` | `direct` | 2 | `missing-element` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.4 Orchestrator and Subagent Decomposition` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 1〜3 は `symptom` です。原因やどこが先に壊れるかを問題文に書かず、計算もしません。計画の `situation` の記録と数字だけを見せます。
  - 選択肢では、壊れる場所を「タスクの境目」「制御の流れ」「結果のまとめ」などの名前だけで書かず、何が起きるかで書きます（まとめ資料の G-1.4-d）。
  - 5 は、全体をやり直す誤りの選択肢を、失敗の扱いのところだけが正解と違う形にします（計画の `avoid`）。ほかの選択肢の書き出しはそろえません。
  - 6 の正解の選択肢は、問題文の要件の言い回しをくり返さないでください（計画の `avoid`）。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - 問題文は 110語までを目安にします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.4-001` | | |
| 2 | `ccarp2612-og-1.4-002` | | |
| 3 | `ccarp2612-og-1.4-003` | | |
| 4 | `ccarp2612-og-1.4-004` | | |
| 5 | `ccarp2612-og-1.4-005` | | |
| 6 | `ccarp2612-og-1.4-006` | | |
