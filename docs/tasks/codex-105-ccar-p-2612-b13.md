# codex-105：CCAR-P 2612 の問題を作る（b13：スキル 1.6）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.6-001` | `plan/d1/ccarp2612-og-1.6-001.json` | single | `public-sector` | `requirement` | `tradeoff` | 3 | `best-approach` |
| 2 | `ccarp2612-og-1.6-002` | `plan/d1/ccarp2612-og-1.6-002.json` | single | `legal-compliance` | `discovery-notes` | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarp2612-og-1.6-003` | `plan/d1/ccarp2612-og-1.6-003.json` | single | `it-ops` | `incident` | `symptom` | 2 | `root-cause` |
| 4 | `ccarp2612-og-1.6-004` | `plan/d1/ccarp2612-og-1.6-004.json` | single | `education` | `architecture` | `knowledge` | 2 | `evaluate-proposal` |
| 5 | `ccarp2612-og-1.6-005` | `plan/d1/ccarp2612-og-1.6-005.json` | single | `fin-services` | `throughput` | `tradeoff` | 3 | `best-approach` |
| 6 | `ccarp2612-og-1.6-006` | `plan/d1/ccarp2612-og-1.6-006.json` | dropdown（5行） | `saas-tenant` | `adr` | `direct` | 2 | `yes-no-valid` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.6 Deployment Surface and Agent Runtime Selection` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.6.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
- **どの提供面・実行環境で何が使えるか、どこにデータが残るかは、計画の `situation` のとおり、組織の調べた事実として問題文に書きます。** 覚えていないと解けない書き方にしません（まとめ資料の G-1.6-a〜e）。ガイドの4つの名前（Anthropic API、Amazon Bedrock、Google Vertex AI、Microsoft Foundry）以外の提供面の名前、機能の一覧、ベータのヘッダー、地域の値は書きません。
  - 3 は `symptom` です。原因（会話の記録が、消えたコンテナのローカルのディスクにだけあったこと）を問題文に書かず、計画の記録と数字だけを見せます。
  - 4 は `knowledge` です。正解は、実行環境が何を受け持ち、チームが何を受け持つかという変わらない概念で決まります。製品の一覧や日付で決まる書き方にしません。
  - 6 はドロップダウン（YES/NO、`yes-no-valid`）です。作問ガイドの「4-6」に従い、要件の文を問題文の前半に置き、最後は決まった文（"For each statement, select Yes if it is valid, or No if it is not."）にします。どの行が Yes かは書きません。Yes の行にだけ根拠や細部を書きません。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢の長さと形をそろえます。
  - **選択肢の「受け入れること」（accept …）は、どれも中立の書き方にします。** 誤りの選択肢の受け入れることに、欠点をにおわせる言葉を入れません（b10 のレビューで、選択肢だけで5問とも当てられたため）。
  - 問題文は 110語までを目安にします。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.6-001` | 完了 | `8101b83`。計画どおり。呼び出し間の状態の保管義務、組織が調べた提供側の保持、既存ホストと開発者2人の制約を問題文に提示。 |
| 2 | `ccarp2612-og-1.6-002` | 完了 | `8040eb4`。計画どおり。92%の下限、94%・87%・90%の評価、4週間後の開始日と提供予定日未定、データ契約を提示。選択肢の受け入れることは中立に記述。 |
| 3 | `ccarp2612-og-1.6-003` | 完了 | `ad85171`。計画どおり。14/31件と残り17件、同じ待機時間、正しいID、両群のキャッシュ読み取りを提示。問題文には記録の保管場所や原因を書いていない。 |
| 4 | `ccarp2612-og-1.6-004` | 完了 | `90df45b`。計画どおり。大学側の設計・運用案を提示し、サンドボックスを移した場合の責任分担を問う。製品一覧や日付には依存しない。 |
| 5 | `ccarp2612-og-1.6-005` | 完了 | `5d8ac61`。計画どおり。p95の要件3秒、実測1.9・3.6・5.2・2.1秒、新しいホスト群を運用しない制約、既存サービスの担当を提示。 |
| 6 | `ccarp2612-og-1.6-006` | 完了 | `cc83640`。計画どおりの5行、Yes 4行・No 1行。7日以内の全データ削除を前半に記載し、最後は指定文。各行14語（空白区切り）で、Yesだけに理由や細部を付けていない。 |

- 2026-12-14実施。開始時は指定の `content/ccar-p-2612-author` で未コミット変更なし。`git merge --no-edit app/ccar-p-2612-batches` で取り込んだ（`1d96943`）。
- 英語6問を作成し、各問だけを1コミットにした。和訳は別工程のため、すべて `ja.status: todo`。補足は追加していない。計画の事実・数値・正誤・参考資料を維持し、計画への修正依頼はない。
- 1問ごとに `./dev validate`、全体の `./dev py tools/check_ccar_f.py --exam ccar-p-2612`、`./dev check` を実行。`./dev validate` と `./dev check`（159テスト・検証・ビルド）はすべて成功。最後にも `./dev check` を実行した。
- 全体の作問チェックは、既存の `ccarp2612-og-3.8-005` と更新された計画の `references` が一致しないため終了コード1。これは別指示書 `codex-160-ccar-p-2612-d3-user-fix1.md` の作り直し対象であり、本指示書では変更しなかった。既存のb34の引き継ぎと同様、今回の問題を `.cache/ccar-p-2612/b13-check/questions/` に分け、`--questions .cache/ccar-p-2612/b13-check/questions` を付けた作問チェックでも1問ごとに確認した。今回の6問は最終結果でエラー0件・警告0件。
- 残った警告：検証の問題数89/180は量産途中のため。全体の作問チェックには対象外の既存4件（`3.6-001` の問題文119語、`3.8-004` の解説48語と理由・解説合計129語、`3.8-005` の問題文135語）が残る。
- 問題文は空白区切りで順に93・97・95・89・95・82語。4択の選択肢は21〜25語で長さと形をそろえ、正解だけに問題文の事実を理由として添えていない。ドロップダウンは要件を前半に置き、各行を独立に判断できる形にした。
- 未作問・未コミットの問題や再開待ちはない。pushはしていない。レビューを依頼する（レビュー終了後にユーザーが統合）。
