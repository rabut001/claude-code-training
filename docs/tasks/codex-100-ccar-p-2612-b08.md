# codex-100：CCAR-P 2612 の問題を作る（b08：スキル 1.1）

- 状態：完了
- 担当：Codex
- ブランチ：`content/ccar-p-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-p-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccar-p-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## やること

| 順 | 問題ID | 計画 | 型（type） | 現場 | 材料 | 型（pattern） | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|---|
| 1 | `ccarp2612-og-1.1-001` | `plan/d1/ccarp2612-og-1.1-001.json` | dropdown（5行） | `logistics` | `process` | `direct` | 2 | `actor` |
| 2 | `ccarp2612-og-1.1-002` | `plan/d1/ccarp2612-og-1.1-002.json` | single | `legal-compliance` | `proposal` | `tradeoff` | 3 | `evaluate-proposal` |
| 3 | `ccarp2612-og-1.1-003` | `plan/d1/ccarp2612-og-1.1-003.json` | single | `saas-tenant` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccarp2612-og-1.1-004` | `plan/d1/ccarp2612-og-1.1-004.json` | single | `education` | `eval-results` | `symptom` | 3 | `most-effective` |
| 5 | `ccarp2612-og-1.1-005` | `plan/d1/ccarp2612-og-1.1-005.json` | single | `public-sector` | `adr` | `direct` | 2 | `evaluate-proposal` |

- 置き場所：`data/questions/ccar-p-2612/d1/`
- `subdomain` は、すべて `1.1 Task Delegation Between Claude and Humans` です。
- 材料：表の計画、`docs/ccar-p-2612/authoring-guide.md`、`docs/ccar-p-2612/notes/00-exam.md`、`docs/ccar-p-2612/notes/ts/1.1.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccar-p-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 1 はドロップダウン（主体）です。作問ガイドの「4-6」に従い、答えの一覧の意味と事実を問題文の前半に短い文で書き、最後は決まった文（"For each task, select who should perform it."）にします。どの事実がどの行に効くかは書きません。行は受け持つ側の動詞で始めます。
  - 4 は `symptom` です。原因（試験官が Claude の提案に従っていること）を問題文に書かず、計画の数字だけを見せます。
  - 計画の `avoid` に「どの問題文の事実が、どの選択肢を退けるか」と計算があります。その事実と数字はすべて問題文に入れます。法令や規制の名前は書きません。
  - **正解の選択肢にだけ、問題文の事実を理由として書かない。** 選択肢は「打つ手；受け入れること」の形で、長さをそろえます。
  - 問題文は 110語までを目安にします。事実が多いときは、選択肢を退けるのに使わない言い回しを削ります。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarp2612-og-1.1-001` | 作問済み | 計画どおり5行。主体の定義と全条件を90語に収めた。3確認に合格、この問題の警告なし。コミット `a11125b`。 |
| 2 | `ccarp2612-og-1.1-002` | 作問済み | 計画どおり。訂正可能性・短い期限・不確かさの捕捉率をすべて問題文に残した。3確認に合格、この問題の警告なし。コミット `c268ea5`。 |
| 3 | `ccarp2612-og-1.1-003` | 作問済み | 計画どおり。全件委任20件・少額委任14件・全件承認後1件、全件レビュー50時間・手作業1,000時間を再計算。3確認に合格、この問題の警告なし。コミット `129d812`。 |
| 4 | `ccarp2612-og-1.1-004` | 作問済み | 計画どおりsymptom。原因を明記せず95%・70%・68%、600件・80件、3時間、見落とし9%→2%を記載。3確認に合格、この問題の警告なし。コミット `28c02a4`。 |
| 5 | `ccarp2612-og-1.1-005` | 作問済み | 計画どおり。事前承認・全件事後監査とも月60時間、手作業450時間を再計算し、事後監査との差を時点で判断できるようにした。3確認に合格、この問題の警告なし。コミット `afaf274`。 |

### 実行結果

- 2026-12-14、開始時のブランチは `content/ccar-p-2612-author`、未コミットの変更なし。前提を満たしたため `app/ccar-p-2612-batches` を取り込んだ。`main` は取り込み済みであることも確認。
- 英文5問（single 4問、5行のactor dropdown 1問）を作成し、1問ずつコミットした。全問 `ja.status: todo`。計画の変更・作問不能・計画の補足依頼なし。
- 各問で `./dev validate` → `./dev py tools/check_ccar_f.py --exam ccar-p-2612` → `./dev check` を単独実行し、すべて終了コード0。`./dev check` のテスト159件も合格。最終確認も同じ内容で合格。
- `.cache/ccar-p-2612/sources/S01.txt` は取得済み。公式サンプルとの言い回しの重なりの警告なし。
- 本バッチの5問に警告なし。検証に残る問題数43/180の警告は量産途中のため。計画・問題チェックに残る4警告は既存のバッチのもの：`3.6-001` の問題文119語、`3.8-004` の解説48語と理由・解説合計129語、`3.8-005` の問題文135語。今回の対象外なので変更せず、レビュー側への申し送りとする。
- 再開待ちの作業なし。pushは実行していない。Claudeによるレビュー待ち。
