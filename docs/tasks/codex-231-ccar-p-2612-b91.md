# codex-231：CCAR-P 2612 の問題を作る（b91：スキル 6.2）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d6`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d6` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-6.2-001` | `plan/d6/ccarp2612-og-6.2-001.json` | single | `retail` | `adr` | `tradeoff` | 3 | `evaluate-proposal` |
| 2 | `ccarp2612-og-6.2-002` | `plan/d6/ccarp2612-og-6.2-002.json` | single | `healthcare` | `eval-results` | `tradeoff` | 3 | `evaluate-proposal` |
| 3 | `ccarp2612-og-6.2-003` | `plan/d6/ccarp2612-og-6.2-003.json` | single | `logistics` | `requirement` | `direct` | 2 | `evaluate-proposal` |
| 4 | `ccarp2612-og-6.2-004` | `plan/d6/ccarp2612-og-6.2-004.json` | single | `legal-compliance` | `adr` | `tradeoff` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d6/`
- `subdomain` は、すべて `6.2 Architecture Decision Records` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/6.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **設計記録（ADR）の案の文（決めたこと・その結果）は、問題文に短い引用として見せます。** 関係者の制約（費用の上限、承認の条件、時間の要件、止める手段）は、問題文の事実の文として書きます。記録の欠けている点を問題文で言いません。
  - **数字で決まる問題です。** 計画の `situation` の数字（件数、単価、上限、割合、月数）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。計算の答えは問題文に書きません。
  - 「確かさを言いすぎない」が条件です（G-6.2-b）。言いすぎの選択肢（「保証する」「なくす」など）は、誤りの選択肢の側だけに置きます。正解の選択肢は、計測した数（「600件中3件」など）を述べるだけにし、ほかの選択肢より慎重な言葉を重ねて目立たせません。
  - モデルの実際の名前・廃止の日付・状態の名前で正誤が決まらないようにします（G-6.2-c）。ADR のひな形や節の名前も、正誤の決め手にしません（G-6.2-a）。
  - 誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（4 は事実が多いので、退けるのに使わない背景を先に削る。収まらなければ作業メモに語数と理由を書く）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-6.2-001` | | |
| 2 | `ccarp2612-og-6.2-002` | | |
| 3 | `ccarp2612-og-6.2-003` | | |
| 4 | `ccarp2612-og-6.2-004` | | |
