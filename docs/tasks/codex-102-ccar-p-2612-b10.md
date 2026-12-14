# codex-102：CCAR-P 2612 の問題を作る（b10：スキル 1.3）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.3-001` | `plan/d1/ccarp2612-og-1.3-001.json` | single | `eng-platform` | `discovery-notes` | `tradeoff` | 2 | `best-approach` |
| 2 | `ccarp2612-og-1.3-002` | `plan/d1/ccarp2612-og-1.3-002.json` | single | `insurance` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-1.3-003` | `plan/d1/ccarp2612-og-1.3-003.json` | single | `logistics` | `eval-results` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-1.3-004` | `plan/d1/ccarp2612-og-1.3-004.json` | single | `education` | `trace` | `symptom` | 2 | `root-cause` |
| 5 | `ccarp2612-og-1.3-005` | `plan/d1/ccarp2612-og-1.3-005.json` | single | `it-ops` | `adr` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.3 Architectural Pattern Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 選択肢に「workflow」「agent」「augmented LLM」「Skill」などの型の名前だけを書かず、具体的な設計（次の手をだれが決めるか、何を使い回すか、変更をだれが承認するか）と受け入れることを書きます（まとめ資料の G-1.3-a・G-1.3-b）。
  - 4 は `symptom` です。原因（決まった順番をモデルの選択に任せていること）を問題文に書かず、計画の記録と数字だけを見せます。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - 問題文は 110語までを目安にします（2・3 は数字が多いので、選択肢を退けるのに使わない言い回しを削ります）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.3-001` | | |
| 2 | `ccarp2612-og-1.3-002` | | |
| 3 | `ccarp2612-og-1.3-003` | | |
| 4 | `ccarp2612-og-1.3-004` | | |
| 5 | `ccarp2612-og-1.3-005` | | |
