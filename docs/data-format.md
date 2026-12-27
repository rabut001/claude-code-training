# 問題データの仕様（schema 1）

アプリと問題データの**共通の取り決め**です（だれが何を書くかは `AGENTS.md` の「2」）。
変更するときは、先にユーザーの承認を得てください。
検証の正本は `tools/validate.py` です。`schema/*.json` は同じ内容を JSON Schema で書いた参考資料です。

## 1. ファイルの置き場所

```
data/exams/<exam>.json                         試験の情報
data/editions.json                             試験の版を確かめた日（全試験で1つ。「4-3」）
data/questions/<exam>/<domain>/<id>.json       1問1ファイル
data/doc-gaps/<exam>/<差のID>.json             「注意」の文。1件1ファイル（要る試験だけ。「2-6」）
```

- `<exam>` は試験の `id` です（`ccdv-f`、`ccar-p` など。`data/exams/` にあるもの）。
- `<domain>` は試験ファイルの分野ID（`d1`, `d2`, …）です。
- ファイル名は、問題の `id` に `.json` を付けたものです。
- 文字コードは UTF-8、インデントは2スペース、末尾に改行を入れます。`ensure_ascii` は使わず、日本語はそのまま書きます。

## 2. 問題ファイル

```json
{
  "schema": 1,
  "id": "ccdvf-bz-d2-001",
  "exam": "ccdv-f",
  "domain": "d2",
  "subdomain": "Claude API Mechanics",
  "type": "single",
  "select": 1,
  "difficulty": 2,
  "tags": [],
  "answer": ["a"],
  "en": {
    "question": "Your service calls the Messages API ...",
    "options": [
      { "id": "a", "text": "Execute the requested tools ...", "note": "" },
      { "id": "b", "text": "Append an assistant turn ...", "note": "Prose loses the tool_use_id linkage ..." }
    ],
    "explanation": "The protocol is specific: ..."
  },
  "ja": {
    "status": "draft",
    "question": "あなたのサービスは…",
    "options": [
      { "id": "a", "text": "…", "note": "" },
      { "id": "b", "text": "…", "note": "…" }
    ],
    "explanation": "…"
  },
  "references": [
    { "title": "Anthropic docs — Tool use", "url": "https://docs.anthropic.com/en/docs/build-with-claude/tool-use" }
  ],
  "source": {
    "repo": "Breeganzo/CCDV-F-Preparation",
    "commit": "f3f7759c4fff3244ff88ae9bafeb1a2a72890180",
    "path": "data/questions-d2-apps.js",
    "orig_id": "D2-001",
    "license": "MIT"
  }
}
```

### フィールド

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `schema` | 整数 | ✅ | いまは `1` |
| `id` | 文字列 | ✅ | 問題ID（「3. ID の決め方」）。**一度決めたら変えない** |
| `exam` | 文字列 | ✅ | 試験の `id`（`ccdv-f` など）。`data/exams/` にあるもの |
| `domain` | 文字列 | ✅ | 分野ID。`data/exams/<exam>.json` の `domains[].id` のどれか |
| `scenario` | 文字列 | 試験による | シナリオID（`s1` など）。試験ファイルに `scenarios` がある試験では必須、ない試験では書かない。`domain` は、そのシナリオの主な分野（`scenarios[].domains`）のどれか（「4-2」） |
| `subdomain` | 文字列 / null | ✅ | 分野の中の小項目（英語のまま）。なければ `null` |
| `type` | 文字列 | ✅ | `single`（1つ選ぶ）/ `multi`（複数選ぶ）/ `dropdown`（行ごとにドロップダウンで選ぶ。「2-5」） |
| `select` | 整数 | ✅ | 選ぶ数。`single` なら `1`、`multi` なら `answer` の数と同じ（2以上）、`dropdown` なら行の数（`en.options` の数） |
| `difficulty` | 整数 / null | ✅ | `1`（基礎）・`2`（標準）・`3`（応用）。元データにない場合は `null` |
| `tags` | 文字列の配列 | ✅ | 元データのタグ。なければ `[]` |
| `answer` | 文字列の配列 / オブジェクト | ✅ | 正解の選択肢の `id`。**番号ではなく id で持つ**（シャッフルしてもずれないように）。`dropdown` では、行の `id` から答えの `id` への対応（「2-5」） |
| `en` | オブジェクト | ✅ | 英語の原文（「2-1」）。取り込んだ問題は元の問題集のまま。自作の問題はこのアプリの作成者が書いたもの |
| `ja` | オブジェクト | ✅ | 日本語訳（「2-2」） |
| `doc_gaps` | 文字列の配列 | 任意 | 「注意」を付ける差の ID（「2-6」）。自作の問題だけ。「注意」がない問題では書かない |
| `supplement` | オブジェクト | 任意 | このアプリの作成者による補足（「2-4」）。補足がない問題では書かない |
| `references` | 配列 | ✅ | 参考資料 `{ "title", "url" }`。url は `https://` で始める。なければ `[]` |
| `source` | オブジェクト | ✅ | 出典（「2-3」）。自作の問題は形が違う |

上の表にないフィールドは書かないでください（検証でエラーになります）。
フィールドの並び順は、上の表の順にそろえます（`ja` の後ろは、`doc_gaps`、`supplement` の順）。

### 2-1. `en`（英語の原文）

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `question` | 文字列 | ✅ | 問題文（空にしない） |
| `choices` | 配列 | `dropdown` だけ必須 | ドロップダウンに出す答えの一覧（「2-5」）。ほかの型では書かない |
| `options` | 配列 | ✅ | 選択肢。2〜6個（`dropdown` では行。3〜6個） |
| `options[].id` | 文字列 | ✅ | `a`, `b`, `c`, … の順に付ける（元の並び順のまま） |
| `options[].text` | 文字列 | ✅ | 選択肢の文（空にしない） |
| `options[].note` | 文字列 | ✅ | その選択肢が正しい・誤りである理由。なければ `""` |
| `explanation` | 文字列 | ✅ | 問題全体の解説。なければ `""` |

- `explanation` が `""` の場合は、**正解の選択肢すべてに `note` が必要**です（解説が何もない問題を作らないため）。
- 自作の問題（「2-3」）では、**すべての選択肢に `note` が必要**です。誤りの選択肢にも、なぜ誤りなのかを書きます。
- 自作の問題の `en` は、このアプリの作成者が書いた文章です。取り込んだ問題とは違い、レビューを通した修正をしてかまいません。
- 文章は**プレーンテキスト**です。Markdown は使いません。ただし、コードや識別子をバッククォートで囲む書き方（`` `tool_use` ``）だけは使えます。アプリはバッククォートの部分を等幅フォントで表示します。
- 改行は使いません（元データに改行があれば半角スペースに置き換えます）。

### 2-2. `ja`（日本語訳）

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `status` | 文字列 | ✅ | `todo`（未訳）/ `draft`（訳した。確認はまだ）/ `checked`（AI の確認で OK。公開する）/ `reviewed`（人が訳を読んで確認した） |
| `question` | 文字列 | `todo` 以外で必須 | 問題文の訳 |
| `choices` | 配列 | `dropdown` で `todo` 以外は必須 | `en.choices` と**同じ数・同じ id・同じ順番**。`text` だけを訳す（「2-5」） |
| `options` | 配列 | `todo` 以外で必須 | `en.options` と**同じ数・同じ id・同じ順番** |
| `options[].text` | 文字列 | `todo` 以外で必須 | 選択肢の訳 |
| `options[].note` | 文字列 | `todo` 以外で必須 | `en` の `note` が空でなければ、訳も空にしない |
| `explanation` | 文字列 | `todo` 以外で必須 | `en.explanation` が空でなければ、訳も空にしない |

- 未訳のときは `{ "status": "todo" }` だけを書きます。
- 状態は `todo` → `draft` → `checked` → `reviewed` の順に進みます。

  | 状態 | 付けるとき | 付ける人 |
  |---|---|---|
  | `draft` | 訳し終えたとき | Codex（戻った訳に `checked` などが付いていたら、取り込むときに Claude Code が `draft` に戻す） |
  | `checked` | Claude Code が和訳を英文と照らして確かめ、直すところがなくなったとき | Claude Code |
  | `reviewed` | ユーザーが訳を読んで確認したとき（問題ごと） | ユーザー（ユーザーの指示で Claude Code が付けてもよい） |

- Codex は `checked` と `reviewed` を付けません。
- `checked` か `reviewed` の問題の `ja` を直したら、`status` を `draft` に戻します。確認をやり直すためです。
- `reviewed` は、人が実際に読んだ問題だけに付けます。まとめて付けません。2026-12-20 に、それまで一括で `reviewed` にしていた問題のうち、ユーザーが訳を読んだ記録がないものを `checked` に改めました（記録は `docs/ccar-p-2612/review/translation.md` の「状態の付け替え」）。
- アプリは、`status` が `todo` か `draft` の問題を英語で表示します。確認の済んでいない訳は公開しません。

### 2-3. `source`（出典）

| フィールド | 説明 |
|---|---|
| `repo` | 元リポジトリ（`owner/name`） |
| `commit` | 取り込みに使った commit（40桁）。`data/exams/<exam>.json` の `sources[].commit` と同じ |
| `path` | 元リポジトリ内のファイルパス |
| `orig_id` | 元データでの ID |
| `license` | `MIT` |

**自作の問題**（このアプリの作成者が、公式資料をもとに書いた問題。`AGENTS.md` の「3-1」）は、次の形にします。

```json
"source": { "kind": "original", "license": "MIT" }
```

| フィールド | 説明 |
|---|---|
| `kind` | `original` |
| `license` | `MIT`（このアプリのライセンス） |

試験ファイルの `sources[]` に、`kind` が `original` の出典があるときだけ使えます（「4」）。

### 2-4. `supplement`（このアプリの作成者による補足）

問題の原文（`en`）とその訳（`ja`）とは別に、**このアプリの作成者が書き足す補足**です。
原文の説明が足りない、紛らわしいなど、補足したほうがよい問題にだけ書きます。

```json
"supplement": {
  "ja": "{c} も、ワークフローを選ぶ理由にはなりますが、…",
  "en": "Option {c} can also be a reason to choose a workflow, but …"
}
```

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `ja` | 文字列 | ✅ | 補足の本文（日本語）。空にしない |
| `en` | 文字列 | ✅ | 補足の本文（英語）。`ja` と同じ内容。空にしない |

- **原文や和訳の中に補足を混ぜない**でください。問題の文章と、あとから書き足した補足を区別するためです（取り込んだ問題では、元の作者の文章とこのアプリの作成者の文章の区別にもなります）。
- 補足を書く・変えるときは、**文面をユーザーに確認してもらってから**にします。
- アプリは、答え合わせのときに解説の下へ表示します。日本語で表示しているときは `ja` を「補足（このアプリの作成者による追記）」、英語で表示しているときは `en` を「Supplement (added by the author of this app)」という見出しで出します。
- 書式は `en` / `ja` と同じです（プレーンテキスト、バッククォートだけ使える、改行なし）。
- **選択肢を指すときは `{a}`・`{b}` のように、波かっこで選択肢の `id` を囲みます。** アプリは選択肢の並び順を入れ替えて A, B, C, … と振り直すので、表示のときに、いま画面に出ている記号に置き換えます。「c」のように直接書くと、並びが変わったときに別の選択肢を指してしまいます。
- 取り込みスクリプトをもう一度実行しても、補足は消えません。

### 2-5. ドロップダウンの問題（`dropdown`）

問題文のあとに**行**（短い文）が並び、学習者は**行ごとに、共通の答えの一覧からドロップダウンで1つ選ぶ**問題です。
本番の試験（CCAR-P の 2026/12/07 以降の版）にある形式に合わせたものです（`docs/tasks/claude-004-ccar-p-2612-roadmap.md` の「1」）。

```json
{
  "type": "dropdown",
  "select": 5,
  "answer": { "a": "yes", "b": "no", "c": "no", "d": "no", "e": "yes" },
  "en": {
    "question": "... For each proposed change, select Yes if you would adopt it, or No if you would not.",
    "choices": [
      { "id": "yes", "text": "Yes" },
      { "id": "no", "text": "No" }
    ],
    "options": [
      { "id": "a", "text": "Generate the key once for each label request ...", "note": "The tool can then recognize a repeat ..." },
      { "id": "b", "text": "Raise the wrapper's timeout ...", "note": "Fewer timeouts make duplicates rarer ..." }
    ],
    "explanation": "..."
  },
  "ja": {
    "status": "draft",
    "question": "…",
    "choices": [
      { "id": "yes", "text": "Yes" },
      { "id": "no", "text": "No" }
    ],
    "options": [ { "id": "a", "text": "…", "note": "…" } ],
    "explanation": "…"
  }
}
```

答えの一覧（`choices`）は、次の2つの形のどちらかです。

| 形 | `choices` | 使う場面 |
|---|---|---|
| YES/NO | `yes`（`Yes`）と `no`（`No`）の2つ。この順番 | 行で述べた判断や対策が妥当か（効果があるか、採用するか）を問う |
| 選択 | 3〜4個 | 行が、処理のどの段階に当たるか、どの主体（人、システム、Claude など）が受け持つかを問う |

| フィールド | 決まり |
|---|---|
| `select` | 行の数（`en.options` の数） |
| `answer` | オブジェクト。キーは**すべての行**の `id`（`a`, `b`, …）、値はその行の正解の答えの `id` |
| `en.choices[].id` | YES/NO は `yes` と `no`。選択の形は、英小文字で始まり、英小文字・数字・ハイフンだけの2〜24文字（`auth-server` など）。1文字の id は使わない（行の `id` と区別するため） |
| `en.choices[].text` | ドロップダウンに出す短い言葉（空にしない）。YES/NO は `Yes` と `No` |
| `ja.choices[].text` | 答えの訳。YES/NO は訳さず、`Yes` と `No` のまま（本番の試験の表示に合わせる。ユーザーの決定。2026-12-14）。問題文や行の訳の中でも "Yes"・"No" と書く |
| `en.options` | 行。3〜6個。`id` は `a` から順に付ける |
| `en.options[].note` | その行の答えの理由 |

- 同じ答えを何行で使ってもかまいません。使われない答えがあってもかまいません。
- 採点は、**すべての行が合ったときだけ正解**です。行ごとの部分点はありません。アプリは、答え合わせのときに行ごとの正誤を表示します。
- アプリは行の並び順を入れ替えます。答えの一覧の並び順は入れ替えません（書いた順に出します）。
- `explanation` が `""` の場合は、すべての行に `note` が必要です。
- 補足（「2-4」）では、行を `{a}`・`{b}` のように指せます。アプリは、いま画面に出ている行の番号（「行1」、英語では "row 1"）に置き換えます。
- 問題文の最後に、何をどう選ぶかを短く書きます（YES/NO は "select Yes if ..., or No if ..."、選択の形は "For each ..., select ..."）。決まった文は作問ガイドに、その訳は `docs/translation-guide.md` の「2-2」にあります。

### 2-6. `doc_gaps`（「注意」。試験ガイドと今の資料の違い）

試験ガイドに沿って問うと、今の公式資料と食い違う問題に付ける、短い知らせです（扱いは `docs/authoring/authoring-guide.md` の「3」）。
CCDV-P から使います。過去の試験の問題には付けません。

問題には、差の ID だけを書きます。

```json
"doc_gaps": ["G-2.1-a"]
```

文は、`data/doc-gaps/<exam>/<差のID>.json` に、**差1件につき1ファイル**で書きます。同じ差に関わる問題が何問あっても、書くのも、訳すのも、確かめるのも1回です。

```json
{
  "schema": 1,
  "id": "G-2.1-a",
  "exam": "ccdv-p",
  "checked": "2027-01-10",
  "basis": ["S12"],
  "references": [
    { "title": "Claude API: …", "url": "https://platform.claude.com/docs/en/…" }
  ],
  "en": "The exam guide says …. The current documentation says ….",
  "ja": { "status": "draft", "text": "試験ガイドでは、…とされています。今のドキュメントでは、…とされています。" }
}
```

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `schema`、`exam` | 整数、文字列 | ✅ | 問題ファイルと同じ |
| `id` | 文字列 | ✅ | 差の ID（ファイル名と同じ）。`G-<スキルの番号>-<英小文字1字>`。まとめ資料の差の節で付けた ID と同じ。一度決めたら変えない |
| `checked` | 文字列 | ✅ | 今の資料で事実を確かめた日（`YYYY-MM-DD`） |
| `basis` | 文字列の配列 | ✅ | 根拠の資料の番号（その試験の `sources.md`）。1つ以上 |
| `references` | 配列 | ✅ | 画面に出す公式資料 `{ "title", "url" }`。1件（`basis` のどれか） |
| `en` | 文字列 | ✅ | 英文。約35語まで |
| `ja` | オブジェクト | ✅ | `status`（問題の `ja.status` と同じ4つ。付ける人も同じ。「2-2」）と `text`（約100字まで。`todo` では書かない） |

- 「試験ガイドでは〜。今のドキュメントでは〜。」の形で書き、**資料の番号のある事実だけ**を書きます。意見や勧め、答えの説明は書きません。この条件を満たせば、ユーザーの確認なしで書けます。
- 日付は文に書きません。アプリが `checked` から「（2027/01/10 時点）」と添えます。
- 問題に書いた ID のファイルが、必ずあること。どの問題も使わない差のファイルは残しません。
- アプリは、答え合わせのときに「注意」（英語では "Note"）という見出しで、**解説 → 注意 → 補足**の順に、開いた状態で出します。`ja.status` が `todo` か `draft` のときは、英語で出します。
- 決まった時期の確かめ直しはしません。資料を取り直して、`basis` の資料が変わっていたときだけ確かめ、直して `checked` を更新するか、差がなくなっていれば問題の `doc_gaps` とともに消します。
- 書式は `en` / `ja` と同じです（プレーンテキスト、バッククォートだけ使える、改行なし）。
- `tools/validate.py` が形とファイルの有無を、`tools/check_ccar_f.py` が計画の `gaps`・資料の台帳との一致を確かめます。アプリの画面には、まだ出ません（`docs/tasks/claude-005-authoring-process/roadmap.md` の段階7-3）。

## 3. ID の決め方

`<試験の略号>-<出典の略号>-<元のIDを小文字にしたもの>` とします。使える文字は `a-z 0-9 . -` だけです。
試験の略号は、試験ファイルの `id_prefix` です。

| 試験 | 出典 | 元のID | 問題ID |
|---|---|---|---|
| CCDV-F（`ccdvf`） | Breeganzo（`bz`） | `D2-001` | `ccdvf-bz-d2-001` |
| CCAR-P（`ccarp`） | bajor（`bj`） | `ccarp-1.1-outcome-before-interface` | `ccarp-bj-1.1-outcome-before-interface` |

bajor の元のIDは `ccarp-` で始まるので、その部分を取り除いてから付け直します。

**自作の問題**は、`<試験の略号>-<出典の略号>-<TS>-<3桁の連番>` とします。TS は試験ガイドの Task Statement の番号（`1.2` など）で、先頭の数字は分野の番号と同じにします。連番は TS ごとに `001` から振ります。

試験ガイドの項目に番号がない試験（項目が「スキル」と呼ばれている試験）では、分野ごとに、ガイドに載っている順で `1.1`、`1.2`、… と番号を振り、TS の代わりに使います。
番号とスキルの対応は、その試験の資料（`docs/<試験ID>/exam.md`。過去の試験は、`AGENTS.md` の「3」の表の「見るもの」にある指示書）に書き、一度決めたら変えません。

例（`<試験の略号>` は、試験ファイルの `id_prefix`）：

| 場合 | 問題ID |
|---|---|
| CCAR-F（`ccarf`）の TS 1.2 の3問目 | `ccarf-og-1.2-003` |
| CCDV-F 2026/12/07 以降（`ccdvf2612`）のスキル 2.1 の1問目 | `ccdvf2612-og-2.1-001` |

## 4. 試験ファイル（`data/exams/<exam>.json`）

| フィールド | 説明 |
|---|---|
| `id` / `code` | `ccdv-f` / `CCDV-F` など。`id` は英小文字・数字をハイフンでつないだもの。**一度決めたら変えない**（学習記録のキー） |
| `name.en` / `name.ja` | 試験名 |
| `edition.from` / `edition.until` | その試験ガイドで受験できる期間（`YYYY-MM-DD`、両端を含む）。決まっていない側は `null`（「4-1」） |
| `id_prefix` | 問題IDの先頭に付ける試験の略号（`ccdvf` など）。試験ごとに重複しない |
| `exam.questions` / `exam.minutes` | 本番の問題数と制限時間。問題数は、採点されない問題も含めた本番の数（例：70問。うち採点は60問） |
| `exam.pass_scaled` / `scale_min` / `scale_max` | 合格ライン（スケールスコア） |
| `exam.pass_raw_estimate` | 正答率で見た合格の目安（`(720-100)/900`。公式の値ではない） |
| `domains[]` | 分野。`id`、`name.en` / `name.ja`、`weight`（配分 %）、`mock_items`（模試での出題数。合計は `exam.questions` と同じ。シナリオのある試験では目安で、模試はシナリオ4つを同じ数ずつ出すため、合計3問までずれる） |
| `scenarios[]` | 任意。試験ガイドのシナリオ（「4-2」） |
| `sources[]` | 出典。`abbr`、`repo`、`commit`、`license`、`questions`（取り込む問題数）。自作の問題の出典は `abbr`、`kind`（`original`）、`license`、`questions`（作る予定の問題数）で、`repo` と `commit` は書かない |

### 4-1. 試験ガイドの版（`edition`）

本番の試験は、試験ガイドの改訂で範囲・分野の配分・問題数が変わることがあります。
このアプリでは、**試験ガイドの版が違えば別の試験として扱います**。問題データも版ごとに持ちます（同じ元問題を二重に持ってかまいません）。

- いまある試験の `id`・`id_prefix`・問題IDは変えません。
- 新しい版を足すときは、元の `id` に新しいガイドが有効になる年月（`YYMM`）を付けた試験を作ります。
  `id_prefix` にも同じ年月を付けます。

例（すべての試験の値は、`data/exams/` のファイルが正）：

| 試験 | `id` | `id_prefix` | `edition` |
|---|---|---|---|
| CCDV-F（2026/12/06 以前） | `ccdv-f` | `ccdvf` | `{ "from": null, "until": "2026-12-06" }` |
| CCDV-F（2026/12/07 以降。試験ガイド v1.1） | `ccdv-f-2612` | `ccdvf2612` | `{ "from": "2026-12-07", "until": null }` |

- アプリは `edition` から「2026/12/06 以前」「2026/12/07 以降」のような表示を作り、試験名に添えます。
  ホームのタイルと試験のトップでは、その横に、`until` を過ぎた版は「（旧版）」（赤）、いま受けられる版は「（現行版）」（緑）と添えます。まだ始まっていない版には何も添えません。
  `until` がある試験には、範囲が変わること（過ぎたあとは旧版であること）を、その試験のトップに表示します。
  いまの版に `until` が決まったときは、ホームのタイルにも、範囲が変わる日を目立たない色で添えます。
- `from` は、その版で受験できるようになった日です（CCAR-F は試験が始まった日。試験ガイド v1.0・v1.1 の改訂では出題範囲が変わっていないため）。わからなければ `null` にします。
- 次の改訂の時期が発表されていない試験は `until` を `null` にします。「改訂しない」という意味ではありません。
  Claude の認定試験は、製品の変化に合わせて改訂されることを前提にします。改訂の時期が発表されたら、`until` に旧版が有効な最後の日を入れ、新しい版の試験を足します。

### 4-2. シナリオ（`scenarios`）

試験ガイドで、問題が「シナリオ」（本番の環境を想定した場面）ごとにまとまって出る試験だけが持ちます（例：CCAR-F）。

```json
"scenarios": [
  {
    "id": "s1",
    "name": { "en": "Customer Support Resolution Agent", "ja": "カスタマーサポートの解決エージェント" },
    "description": { "en": "An agent built with …", "ja": "Claude Agent SDK で作ったエージェントが…" },
    "domains": ["d1", "d2", "d5"]
  }
]
```

| フィールド | 説明 |
|---|---|
| `id` | `s1`, `s2`, …（試験ガイドのシナリオの番号） |
| `name` | シナリオの名前（英語は試験ガイドの名前） |
| `description` | シナリオの説明。**試験ガイドの文を写さず**、このアプリの作成者の言葉で書く |
| `domains` | そのシナリオの主な分野（試験ガイドの Primary domains）。`domains[].id` のどれか |

- シナリオを持つ試験では、すべての問題に `scenario` が必要です。問題の `domain` は、そのシナリオの `domains` のどれかにします。
- どのシナリオの主な分野にも入っていない分野があると、検証で警告が出ます。

### 4-3. 版を確かめた日（`data/editions.json`）

アプリの（現行版）（旧版）の印は、データを更新しないかぎり変わりません。新しい試験ガイドが出ても、データを直すまでは古い版に（現行版）と出し続けます。
そこで、版の情報を公式の試験ガイドで確かめた日を**全試験で1つだけ**持ち、ホームの試験の一覧のすぐ上に「現行版・旧版は 2026/12/10 時点の情報です」と出します。

```json
{
  "schema": 1,
  "checked": "2026-12-10",
  "exams": {
    "ccdv-f-2612": "https://…/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf",
    "ccar-f": "https://…/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf",
    "ccar-p-2612": "https://…/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf"
  }
}
```

| フィールド | 説明 |
|---|---|
| `checked` | `exams` の**すべての試験**を確かめた日（`YYYY-MM-DD`） |
| `exams` | 確かめる試験（試験ID）と、その試験の公式の試験ガイドの URL（`https://`） |

- 確かめるときは、**`exams` のすべての試験**について、公式の資格のページから最新の試験ガイドをたどり、版と有効になる日がデータ（`edition`、`exams` の URL）と合っているかを見ます。すべて見終えてから `checked` を更新します。1つの試験だけを見て `checked` を更新してはいけません。
  - 新しい版が出ていたら、「4-1」のとおり `until` と新しい版の試験を足し、`exams` も新しい版に入れ替えます。
  - 試験ガイドの URL が変わっていたら（同じ版でも）、`exams` の URL を直します。
- `exams` には、`checked` の時点で旧版でない試験（`until` がないか、`until` が `checked` 以降の試験）を**すべて**入れます。旧版は入れません（旧版であることは `until` で決まっていて、確かめ直すことがないため）。
  試験を足したのに `exams` に入れ忘れると、`tools/validate.py` がエラーにします。
- ビルドした日は使いません（公開のたびにビルドし直すので、確かめていなくても新しくなってしまうため）。
- `tools/build.py` は、`checked` を `app/data/index.json` の `editions_checked` に入れます。

## 5. 元データとの対応

### Breeganzo（CCDV-F）— `data/questions-*.js`

| 元データ | このデータ |
|---|---|
| `id`（`D2-001`） | `id` = `ccdvf-bz-d2-001`、`source.orig_id` = `D2-001` |
| `d`（1〜8） | `domain` = `d1`〜`d8` |
| `s` | `subdomain` |
| `diff` | `difficulty` |
| `type`、`n` | `type`、`select` |
| `stem` | `en.question` |
| `opts`（配列） | `en.options`（先頭から `a`, `b`, …） |
| `correct`（番号の配列） | `answer`（id の配列） |
| `why` | `en.explanation` |
| `wrong`（`{番号: 理由}`） | 該当する選択肢の `note`。それ以外は `""` |
| `doc`（`{t, u}`） | `references` = `[{ "title": t, "url": u }]` |

`data/questions-r2-supplement.js` の問題も、`d` の値に従って各分野に振り分けます。

### bajor（CCAR-P）— `data/questions/*.json`

| 元データ | このデータ |
|---|---|
| `id` | `id` = `ccarp-bj-…`、`source.orig_id` = 元の値 |
| `domain`（1〜7） | `domain` = `d1`〜`d7` |
| `objectiveId` と目標の文 | `subdomain` = `"1.1 Translate business problems into Claude-based AI solutions"`（目標の文は `blueprint.js` から取る） |
| `difficulty`（文字列） | `difficulty`：`foundational` → `1`、`intermediate` → `2`、`advanced` → `3`（それ以外の値があれば作業メモに報告） |
| `type` | `type`。`select` は正解の数 |
| `prompt` | `en.question` |
| `answers[].text` / `answers[].explanation` | `en.options[].text` / `en.options[].note` |
| `correct`（番号）または `correctIndices`（番号の配列） | `answer`（id の配列） |
| （なし） | `en.explanation` = `""`（正解の選択肢の `note` が解説の代わりになる） |
| `tags` | `tags` |
| `sourceIds` | `references`。`data/sources/*.json` の `id` で引いて `{ "title": name, "url": url }` にする |
