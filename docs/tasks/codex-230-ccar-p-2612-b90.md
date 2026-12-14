# codex-230：CCAR-P 2612 の問題を作る（b90：スキル 6.1）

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
| 1 | `ccarp2612-og-6.1-001` | `plan/d6/ccarp2612-og-6.1-001.json` | single | `it-ops` | `discovery-notes` | `symptom` | 2 | `evaluate-proposal` |
| 2 | `ccarp2612-og-6.1-002` | `plan/d6/ccarp2612-og-6.1-002.json` | single | `fin-services` | `discovery-notes` | `symptom` | 2 | `evaluate-proposal` |
| 3 | `ccarp2612-og-6.1-003` | `plan/d6/ccarp2612-og-6.1-003.json` | single | `saas-tenant` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarp2612-og-6.1-004` | `plan/d6/ccarp2612-og-6.1-004.json` | single | `knowledge-base` | `throughput` | `tradeoff` | 3 | `best-approach` |
| 5 | `ccarp2612-og-6.1-005` | `plan/d6/ccarp2612-og-6.1-005.json` | single | `education` | `proposal` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d6/`
- `subdomain` は、すべて `6.1 Unsupportable Commitments in Requirements and SLAs` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/6.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **約束（SLA の案や要件のメモの文）は、問題文に短い引用として見せます。** どの約束が守れないかを問題文で言いません（1・2 は `symptom`）。
  - **数字で決まる問題です。** 計画の `situation` の数字（秒、件数、1分あたりの上限、月数、時刻）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。計算の答え（「37秒かかる」など）は問題文に書きません。
  - モデルの実際の名前・廃止の日付・状態の名前・上限の値（実際の tier の数字、24時間など）で正誤が決まらないようにします。廃止の時期や上限は、チームが述べた事実として書きます（G-6.1-b、G-6.1-c）。
  - 正解の選択肢を「約束を測れる値に言い直す」のような原則の言葉で書きません。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません（D4・D5 では、選択肢だけの解答役が原則で決まる問題をほとんど当てた）。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。問題文は 110語までです（事実が多いときは、退けるのに使わない背景を削る。収まらなければ作業メモに語数と理由を書く）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-6.1-001` | | |
| 2 | `ccarp2612-og-6.1-002` | | |
| 3 | `ccarp2612-og-6.1-003` | | |
| 4 | `ccarp2612-og-6.1-004` | | |
| 5 | `ccarp2612-og-6.1-005` | | |
