# codex-253：CCAR-P 2612 の問題を作る（b102：スキル 7.3）

- 状態：作業中
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d7`
- 作業フォルダ：`~/repos/claude-code-training.codex-d7`
- 取り込むブランチ：`app/ccar-p-2612-d7`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d7` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d7` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-7.3-001` | `plan/d7/ccarp2612-og-7.3-001.json` | single | `retail` | `incident` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-7.3-002` | `plan/d7/ccarp2612-og-7.3-002.json` | single | `public-sector` | `proposal` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-7.3-003` | `plan/d7/ccarp2612-og-7.3-003.json` | single | `it-ops` | `process` | `symptom` | 2 | `most-effective` |
| 4 | `ccarp2612-og-7.3-004` | `plan/d7/ccarp2612-og-7.3-004.json` | single | `fin-services` | `trace` | `tradeoff` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d7/`
- `subdomain` は、すべて `7.3 Accountability for AI-Generated Code` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/7.3.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- **既知のエラー**：`check_ccar_f.py` の全体のエラーに、`ccarp2612-og-1.3-002` の `references` が計画と合わないものが1件出ます。D7 とは関係のない既知のもので（`codex-251` の「背景」）、この指示書では直しません。エラーがこの1件だけで、7.3 の問題にエラー・警告がなく、`./dev validate` と `./dev check` が成功すれば、コミットしてかまいません。
- このバッチで特に気をつけること：
  - **研究記事の数字を問題文・選択肢・解説に出しません**（`notes/00-exam.md` の「7」の G-7.3-c）。理解しているかどうかは、計画にあるチームの数字（承認にかけた時間、差し戻しの率など）だけで示します。
  - AI のレビューの製品名・レベル・ファイル名で正誤を決めず、効き目で書きます（G-7.3-b）。
  - 1・3 は `symptom` です。原因を問題文で言いません。1・3 は事実が多いので、計画の `avoid` で選択肢を退ける事実を確かめ、それ以外の背景を削って問題文を 110語に収めます。
  - 2・4 の計算（2 の 25×2+95=145≦150、240>150 など）は、計画の `avoid` のとおりに問題文の数字で成り立つようにします。
  - 正解の選択肢を、原則の言葉（「人が責任を持つ」「所有を保つ」など）で書かないでください。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-7.3-001` | 完了 | 計画どおり作成。症状と退ける事実を残して問題文を110語以内にした。7.3 のエラー・警告なし。 |
| 2 | `ccarp2612-og-7.3-002` | 完了 | 計画どおり作成。正解の必要件数は25×2+95=145で150以内、二承認を全件に残す案は240件。7.3 のエラー・警告なし。 |
| 3 | `ccarp2612-og-7.3-003` | 完了 | 計画どおり作成。問題文は原因を名指しせず、チームの推移・差し戻し調査・二承認の試行結果を残した。7.3 のエラー・警告なし。 |
| 4 | `ccarp2612-og-7.3-004` | | |
