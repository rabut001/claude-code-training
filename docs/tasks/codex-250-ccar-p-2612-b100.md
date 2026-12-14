# codex-250：CCAR-P 2612 の問題を作る（b100：スキル 7.1）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d7`
- 作業フォルダ：`~/repos/claude-code-training.codex-d7`
- 取り込むブランチ：`app/ccar-p-2612-d7`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d7` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d7` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-7.1-001` | `plan/d7/ccarp2612-og-7.1-001.json` | single | `it-ops` | `config` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-7.1-002` | `plan/d7/ccarp2612-og-7.1-002.json` | single | `fin-services` | `incident` | `symptom` | 2 | `root-cause` |
| 3 | `ccarp2612-og-7.1-003` | `plan/d7/ccarp2612-og-7.1-003.json` | single | `saas-tenant` | `process` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarp2612-og-7.1-004` | `plan/d7/ccarp2612-og-7.1-004.json` | single | `logistics` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |
| 5 | `ccarp2612-og-7.1-005` | `plan/d7/ccarp2612-og-7.1-005.json` | single | `education` | `config` | `direct` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d7/`
- `subdomain` は、すべて `7.1 Packaging and Distributing Claude Code Workflows` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/7.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - この worktree での D7 の最初の作業です。最初に `git merge --no-edit app/ccar-p-2612-d7` を行い、`docs/ccar-p-2612/plan/d7/` があることを確かめます。
  - **設定のキーの名前・ファイルの場所・優先順位の細部で正誤を決めません**（`notes/00-exam.md` の「7」の G-7.1-a・b）。正誤を決める振る舞い（組織の方針は上書きできない、許可の一覧は足し合わされる、など）は、計画の `situation` が求める範囲だけ問題文に書き、計画が「書かない」とした仕組み（2 の、一覧の足し合わせ方など）は書きません。
  - 計画の `avoid` に、どの事実がどの選択肢を退けるかがあります。その事実は、すべて問題文に入れます。
  - 正解の選択肢を、原則の言葉（「中央で強制する」「最小権限」など）で書かないでください。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。
  - 2 は `symptom` です。原因を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-7.1-001` | | |
| 2 | `ccarp2612-og-7.1-002` | | |
| 3 | `ccarp2612-og-7.1-003` | | |
| 4 | `ccarp2612-og-7.1-004` | | |
| 5 | `ccarp2612-og-7.1-005` | | |
