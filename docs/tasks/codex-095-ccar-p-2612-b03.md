# codex-095：CCAR-P 2612 の問題を作る（b03：スキル 3.4）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-3.4-001` | `plan/d3/ccarp2612-og-3.4-001.json` | single | `knowledge-base` | `architecture` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-3.4-002` | `plan/d3/ccarp2612-og-3.4-002.json` | single | `it-ops` | `trace` | `direct` | 2 | `missing-element` |
| 3 | `ccarp2612-og-3.4-003` | `plan/d3/ccarp2612-og-3.4-003.json` | single | `retail` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 4 | `ccarp2612-og-3.4-004` | `plan/d3/ccarp2612-og-3.4-004.json` | single | `saas-tenant` | `throughput` | `symptom` | 3 | `missing-element` |
| 5 | `ccarp2612-og-3.4-005` | `plan/d3/ccarp2612-og-3.4-005.json` | single | `healthcare` | `incident` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d3/`
- `subdomain` は、すべて `3.4 Instrumentation and Monitoring Gaps` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/3.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - **問題文の事実で正誤が決まる問題です。** 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」を書いてあります（すでに集めている信号、事故の間に動かなかった数字、件数、データの扱いの決まりなど）。その事実は必ず問題文に入れます。
  - 1 と 4 は計画の `situation` が詰まっています。問題文の 110語に収めるときは、`avoid` が頼る事実を残し、ほかの言い回しを削ります。
  - `symptom` の問題（1、3、4）は、原因や足りない信号を問題文に書きません。
  - 信号は「何を、どの単位で記録し、何で知らせるか」を言葉で書きます。span・metric・属性・環境変数の名前は書きません（`notes/ts/3.4.md` の G-3.4 の方針）。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-3.4-001` | 完了 | 計画どおり。必須の検証3件に合格し、1問だけコミット済み。新規警告なし。 |
| 2 | `ccarp2612-og-3.4-002` | 完了 | 計画どおり。必須の検証3件に合格し、1問だけコミット済み。新規警告なし。 |
| 3 | `ccarp2612-og-3.4-003` | 完了 | 計画どおり。必須の検証3件に合格し、1問だけコミット済み。新規警告なし。 |
| 4 | `ccarp2612-og-3.4-004` | 完了 | 計画どおり。必須の検証3件に合格し、1問だけコミット済み。新規警告なし。 |
| 5 | `ccarp2612-og-3.4-005` | 完了 | 計画どおり。必須の検証3件に合格し、1問だけコミット済み。新規警告なし。 |

### 実施結果

- 前提を確認：`content/ccar-p-2612-author`、未コミット変更なし。その後 `git merge --no-edit app/ccar-p-2612-batches` を実行。
- 英語の単一選択問題5問（`ccarp2612-og-3.4-001`〜`005`）を作成し、1問ずつコミット。和訳は指示どおり `todo`。
- 各問で `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` に合格。最終確認も159テスト・検証・ビルドに合格。
- 計画の変更・追加資料の依頼はなし。問題文を110語以内に収めるため状況説明を圧縮したが、各誤答を退ける数値・既存の記録・動かなかった指標・データの扱いの条件を保持した。症状型では原因や欠けている監視信号を明示していない。
- 残った警告：予定180問に対し作問済み23問（量産途中）。既存の `ccarp2612-og-3.8-004` の `explanation` 48語（上限30語）と理由・解説の合計129語（上限105語）の2件。本指示書の対象外で、新規5問の警告はなし。
- S01のキャッシュは既存のものを使用。公式サンプルとの言い回しの重なり検査に新規警告なし。
- 再開位置：全5問コミット済みで、未作問の対象はなし。Claudeによるレビュー待ち。pushは行っていない。
