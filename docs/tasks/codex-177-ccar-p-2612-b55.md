# codex-177：CCAR-P 2612 の問題を作る（b55：スキル 4.6）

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
| 1 | `ccarp2612-og-4.6-001` | `plan/d4/ccarp2612-og-4.6-001.json` | single | `saas-tenant` | `cost-telemetry` | `symptom` | 3 | `most-effective` |
| 2 | `ccarp2612-og-4.6-002` | `plan/d4/ccarp2612-og-4.6-002.json` | single | `retail` | `trace` | `symptom` | 2 | `most-effective` |
| 3 | `ccarp2612-og-4.6-003` | `plan/d4/ccarp2612-og-4.6-003.json` | single | `eng-platform` | `cost-telemetry` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-4.6-004` | `plan/d4/ccarp2612-og-4.6-004.json` | single | `insurance` | `trace` | `tradeoff` | 3 | `best-approach` |

- 置き場所：`data/questions/ccar-p-2612/d4/`
- `subdomain` は、すべて `4.6 Cost and Latency Optimization` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/4.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **計算で決まる問題です。** 計画の `situation` の内訳（部品ごとのトークン、キャッシュの読み書き、呼び出しの数、秒、費用の割合）と、品質の下限・試した結果の数字は、すべて問題文に入れます。計画の `avoid` に、どの数字がどの選択肢を退けるかの計算があります。
  - **Claude の出力は、公式ドキュメントにある実際の形式で見せます**（作問ガイドの「4-1」）。1 の `usage`（`cache_read_input_tokens`、`cache_creation_input_tokens`、`input_tokens`）と 2 の `stop_reason`（`max_tokens`）は、計画のとおりにバッククォートで引用します。独自のログ行を作りません。
  - キャッシュの有効期間、料金の倍率、最小の長さ、価格表の値、モデル名、機能の名前（tool search など）は出しません。モデルの段階は相対的な言い方で書きます。effort と fast mode は選択肢にしません（G-4.6-b・d）。
  - 1・2 は `symptom` です。原因（ツールの並び順が変わってキャッシュが効かない、出力の上限で切れて送り直している）を問題文で言いません。
  - 選択肢の長さをそろえ、正解の選択肢にだけ数字や問題文の細部・理由を書きません。「受け入れること」は中立に書きます。問題文は 110語までです。収まらなければ、作業メモに語数と理由を書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-4.6-001` | 完了 | `0b90f24`。計画変更なし。問題文126語：要求された usage 2件の全フィールド値、構築順序、費用内訳、品質の下限・現状・試行結果を残すため。読み取り比率は約94%対0%、短い応答の節約は該当テナント費用の約4%。validate・計画検査・check 成功。 |
| 2 | `ccarp2612-og-4.6-002` | 完了 | `a92882f`。計画変更なし。問題文123語：2回の stop_reason・上限・所要時間、件数割合、最長出力、初動時間、品質比較を省かないため。12%の21秒経路を約12秒にでき、キャッシュだけでは約19秒より短くならない。validate・計画検査・check 成功。 |
| 3 | `ccarp2612-og-4.6-003` | 完了 | `28fd3d1`。計画変更なし。この問題の警告なし。節約57.4%、検出93%で要件内。まとめ資料4.6「Question angles」003には12時間・less historyという古い記述が残るが、計画の06:00→09:00（3時間）・release-note headingsを採用。validate・計画検査・check 成功。 |
| 4 | `ccarp2612-og-4.6-004` | 完了 | `61a0c47`。計画変更なし。この問題の警告なし。20ターンで費用38%減・完了95%、12ターンでは完了86%、小さい段階では82%、プレフィックス半減では節約約3%。validate・計画検査・check 成功。 |

- 英文4問を各1コミットで作成。和訳は指示どおり全問 `todo`。取り込むブランチは既に取り込み済みで、今回の merge は Already up to date。
- 各問で `./dev validate`、`./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` を実行。全て成功し、テストは159件成功。公式サンプルは既存の S01 の索引から chunks/S01.md を通読し、言い回し・題材の流用がないことを確認。
- 最終の計画検査はエラー0件・警告12件。今回追加分は001・002の語数超過2件だけ（上記理由）。既存10件は3.1-001の解説と理由合計、3.1-002・3.4-002・3.6-001の問題文、3.8-004の解説と理由合計、4.5-002・003・005の問題文。validate の問題数警告は試験全体が120/180問の量産途中のため。
- 申し送り：計画への変更依頼はなし。まとめ資料の003の古い記述のみ、Claude側で更新をお願いします。レビュー待ち。pushは実行していません。
