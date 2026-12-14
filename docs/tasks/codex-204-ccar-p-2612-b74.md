# codex-204：CCAR-P 2612 の問題を作る（b74：スキル 5.5）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d5`
- 作業フォルダ：`~/repos/claude-code-training.codex-d5`
- 取り込むブランチ：`app/ccar-p-2612-d5`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d5` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d5` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-5.5-001` | `plan/d5/ccarp2612-og-5.5-001.json` | single | `eng-platform` | `handoff` | `knowledge` | 3 | `best-approach` |
| 2 | `ccarp2612-og-5.5-002` | `plan/d5/ccarp2612-og-5.5-002.json` | dropdown（5行） | `insurance` | `requirement` | `direct` | 2 | `yes-no-effective` |
| 3 | `ccarp2612-og-5.5-003` | `plan/d5/ccarp2612-og-5.5-003.json` | single | `legal-compliance` | `discovery-notes` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-5.5-004` | `plan/d5/ccarp2612-og-5.5-004.json` | single | `knowledge-base` | `incident` | `symptom` | 2 | `most-effective` |
| 5 | `ccarp2612-og-5.5-005` | `plan/d5/ccarp2612-og-5.5-005.json` | single | `saas-tenant` | `adr` | `tradeoff` | 3 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d5/`
- `subdomain` は、すべて `5.5 Architectural Controls for Compliance Obligations` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/5.5.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **義務は、規制の名前ではなく中身（どこで処理するか、どれだけ保持するか、何をだれのために記録するか、だれが見てよいか）で書きます。** 計画の `situation` の数字と事実（保持の期間、記録に入っている項目、対象の組織やパス、件数）は、すべて問題文に入れます。計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。
  - 製品の機能は、問題文に働きとして書きます（「応答は推論が行われた場所を返す」など）。パラメーターやフィールドの名前、保持の日数の既定値、提供面ごとの対応の一覧で正誤が決まらないようにします（G-5.5-b・c）。
  - 1 は `knowledge` です。ゼロデータ保持は組織ごとに有効になることが決め手です。「提供者は何も保持しない」と書く選択肢は作りません。
  - 2 はドロップダウン（YES/NO、Yes は3行）です。義務は問題文の前半に短い事実の文で書き、最後は作問ガイドの「4-2」の決まった文にします。
  - 4 は `symptom` です。原因（伏せ字の処理がプレビューの経路を通らない）を問題文で言いません。
  - 前のバッチでは、選択肢だけの解答役が数字や期限で決まる問題だけを外しました。正解の選択肢を原則の言葉で書かず、誤りの選択肢の「受け入れること」に欠点をにおわせる言葉を入れないでください。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（事実が多いときは、退けるのに使わない背景を削る）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-5.5-001` | | |
| 2 | `ccarp2612-og-5.5-002` | | |
| 3 | `ccarp2612-og-5.5-003` | | |
| 4 | `ccarp2612-og-5.5-004` | | |
| 5 | `ccarp2612-og-5.5-005` | | |
