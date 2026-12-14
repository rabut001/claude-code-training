# codex-252：CCAR-P 2612 の問題を作る（b101：スキル 7.2）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author-d7`
- 作業フォルダ：`~/repos/claude-code-training.codex-d7`
- 取り込むブランチ：`app/ccar-p-2612-d7`（`app/ccar-p-2612-batches` の代わりに、これを `git merge --no-edit app/ccar-p-2612-d7` で取り込む）
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」と「分野ごとに並行して作るとき」
- 前提：今いるブランチが `content/ccar-p-2612-author-d7` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-7.2-001` | `plan/d7/ccarp2612-og-7.2-001.json` | single | `insurance` | `config` | `direct` | 2 | `best-approach` |
| 2 | `ccarp2612-og-7.2-002` | `plan/d7/ccarp2612-og-7.2-002.json` | single | `eng-platform` | `proposal` | `tradeoff` | 3 | `best-approach` |
| 3 | `ccarp2612-og-7.2-003` | `plan/d7/ccarp2612-og-7.2-003.json` | single | `legal-compliance` | `trace` | `symptom` | 3 | `most-effective` |
| 4 | `ccarp2612-og-7.2-004` | `plan/d7/ccarp2612-og-7.2-004.json` | single | `knowledge-base` | `process` | `knowledge` | 2 | `best-approach` |
| 5 | `ccarp2612-og-7.2-005` | `plan/d7/ccarp2612-og-7.2-005.json` | single | `healthcare` | `config` | `direct` | 3 | `most-effective` |

- 置き場所：`data/questions/ccar-p-2612/d7/`
- `subdomain` は、すべて `7.2 Agent SDK and Claude Code Configuration` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/7.2.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- **既知のエラー**：`check_ccar_f.py` の全体のエラーに、`ccarp2612-og-1.3-002` の `references` が計画と合わないものが1件出ます。D7 とは関係のない既知のもので（`codex-251` の「背景」）、この指示書では直しません。エラーがこの1件だけで、7.2 の問題にエラー・警告がなく、`./dev validate` と `./dev check` が成功すれば、コミットしてかまいません。
- このバッチで特に気をつけること：
  - **モードの名前は、その効き目と一緒に書いてよい**のですが、既定のモード・版・フラグの綴り・設定のキーの名前で正誤を決めません（`notes/00-exam.md` の「7」の G-7.2-a〜g）。問題文に書く事実は、計画の `situation` が求めるものだけです。
  - Claude Code の出力（トランスクリプト、設定の抜粋）を見せるときは、計画どおり短いバッククォートの引用にし、独自の形式のログ行は作りません（作問ガイドの「4-1」）。
  - 2・3 は事実が多い問題です。計画の `avoid` で、どの事実がどの選択肢を退けるかを確かめ、それ以外の背景を削って問題文を 110語に収めます。
  - 3 は `symptom` です。原因（チェックがサブエージェントの定義の中にあること）を問題文で言いません。
  - 4 は `knowledge` ですが、名前や値を覚えていることで正誤を決めず、計画の `tests` の振る舞いで決めます。
  - 正解の選択肢を、原則の言葉（「最小権限」「決定的に強制する」など）で書かないでください。誤りの選択肢の「受け入れること」に、欠点をにおわせる言葉を入れません。
  - 選択肢の長さをそろえ、正解の選択肢がいちばん長くならないようにし、正解の選択肢にだけ数字や問題文の細部・理由を書きません。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-7.2-001` | 作問済み | 計画どおり。validate・check 成功。計画検証は既知の 1.3-002 のエラー1件のみ、7.2 の警告なし。 |
| 2 | `ccarp2612-og-7.2-002` | 作問済み | 計画どおり。必要な事実を残して110語以内。validate・check 成功、7.2 のエラー・警告なし。 |
| 3 | `ccarp2612-og-7.2-003` | 作問済み | 計画どおり。設定・症状のみを示し、適用範囲の原因説明は省略。validate・check 成功、7.2 のエラー・警告なし。 |
| 4 | `ccarp2612-og-7.2-004` | 作問済み | 計画どおり。モード間の振る舞いで正誤を判断する構成。validate・check 成功、7.2 のエラー・警告なし。 |
| 5 | `ccarp2612-og-7.2-005` | 作問済み | 計画どおり。設定とコマンド形式は短い引用、実行件数は文章で提示。validate・check 成功、7.2 のエラー・警告なし。 |

### 完了記録（2026-12-15）

- 前提確認：指定の worktree・ブランチで、開始時の未コミット変更なし。`app/ccar-p-2612-d7` のみ取り込んだ。
- 7.2 の英語問題を5問作成し、1問ずつ検証・コミットした。和訳は全問 `todo`。計画の変更・見送り・判断保留はない。3・4 の長い誤答は最終確認で短くし、それぞれ単独で再検証・コミットした。
- 問題文の語数は順に98・102・105・84・98語。選択肢の語数は順に26〜28・26〜27・25〜28・26〜27・25〜26語（`check_ccar_f.py` の `words` で集計）。正解だけが長くならないようにそろえた。
- 各問の `./dev validate` と `./dev check` は成功。最終の `./dev check` も159テスト・検証・ビルドが成功した。
- `./dev py tools/check_ccar_f.py --exam ccar-p-2612` は、指示書で許可された既知の `ccarp2612-og-1.3-002` の references 不一致1件だけがエラー。7.2 の5問にはエラー・警告なし。
- 全体検証に残る警告は、他分野の既存の語数警告15件（3.1・3.4・3.6・3.8・4.5・4.6・4.7・5.4・5.5）と、試験全体が163/180問という作問途中の件数警告。担当外なので変更していない。
- `.cache/ccar-p-2612/sources/S01.txt` は取得済みのものを使用。公式サンプルとの言い回しの重複警告なし。
- 申し送り：5問のレビューをお願いします。push・main へのマージは行っていない。
