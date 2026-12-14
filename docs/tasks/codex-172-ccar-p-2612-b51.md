# codex-172：CCAR-P 2612 の問題を作る（b51：スキル 4.2）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccar-p-2612-d4`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d4` で取り込む。`docs/ccar-p-2612/batches.md` の「分野ごとに並行して作るとき」）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-4.2-001` | `plan/d4/ccarp2612-og-4.2-001.json` | single | `logistics` | `process` | `direct` | 2 | `best-approach` |
| 2 | `ccarp2612-og-4.2-002` | `plan/d4/ccarp2612-og-4.2-002.json` | single | `public-sector` | `discovery-notes` | `direct` | 2 | `best-approach` |
| 3 | `ccarp2612-og-4.2-003` | `plan/d4/ccarp2612-og-4.2-003.json` | single | `fin-services` | `eval-results` | `tradeoff` | 3 | `best-approach` |
| 4 | `ccarp2612-og-4.2-004` | `plan/d4/ccarp2612-og-4.2-004.json` | single | `education` | `proposal` | `knowledge` | 2 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.2 Deriving Evaluations from Business Processes` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **数字で決まる問題です。** 計画の `situation` の数字（割合、件数、レビューできる数、得点の計算）は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - 評価の方法は、何をするかで書きます。「capability」「regression」「SMART」などの名前や、セットの大きさ・有意差の検定で正誤が決まる書き方にしません（G-4.2-b〜d）。
  - 1 の誤りの選択肢3つは、それぞれ別の問題文の事実で退けられます。3つの書き出しをそろえません。
  - 4 は `knowledge` です。正解の選択肢が教科書の原則の言い回しにならないよう、ほかの選択肢と同じ形（打つ手と理由の重さをそろえる）にします。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.2-001` | 完了 | 9155e59。計画どおり。問題文84語、選択肢24/25/25/25語、理由と解説89語。新規警告なし。 |
| 2 | `ccarp2612-og-4.2-002` | 完了 | 6875cc9。問題文100語、選択肢27/28/26/26語、理由と解説90語。新規警告なし。計画avoidの「264誤りを320申請に分散して84.0%」は不可能（1申請1誤りでも不合格は264件、合格率は最低86.8%）。数値は計画どおり保持し、正誤は目標を最も直接測る単位で判断する問いとした。申請単位の順位逆転は可能だが、この候補が85%未達とは説明していない。 |
| 3 | `ccarp2612-og-4.2-003` | 完了 | a13eac0。計画どおり。6%×150≒9件と専門家150件の使い分け、本番露出前の関門を判断条件にした。問題文99語、選択肢すべて30語、理由と解説95語。新規警告なし。 |
| 4 | `ccarp2612-og-4.2-004` | 完了 | f6702ff。問題文93語、選択肢28/28/30/28語、理由と解説94語。4択とも打つ手＋becauseの形。400件は396正解なので「generally marks correctly」と表現。対応の内訳は不明なため、計画の「24 right marks broke」は「24 fewer passes」とした。新規警告なし。 |

- 2026-12-14：前提（指定worktree・ブランチ、未コミット変更なし）を確認。`git merge --no-edit app/ccar-p-2612-d4` は Already up to date。ほかのappブランチは取り込んでいない。
- 英語4問を作成し、1問ずつコミット。和訳は指示どおり `todo`。各問で `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` をすべて通過。テスト159件成功。S01は既存の取得済みファイルがあり、サンプルとの重なり確認も有効。
- この4問の警告は0件。既存の語数警告7件（3.1-001の解説・合計、3.1-002/3.4-002/3.6-001の問題文、3.8-004の解説・合計）は本バッチの対象外なので維持。validateの予定180問に対する102問の警告は量産途中のため。
- 計画への申し送りは002の補足計算と004の減少数の表現（上表）。計画ファイルは変更していない。全問コミット済み。pushはしていない。Claudeによるレビュー待ち。
