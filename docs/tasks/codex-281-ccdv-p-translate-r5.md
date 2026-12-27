# codex-281：Claude Certified Developer – Professional の和訳（残りの5回目：4.2、5.1、5.2、5.3 と、3回目の直し）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`3fbf40f3e3068906e523128a8596ba445b0692e0`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d4/ccdvp-og-4.2-001.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-002.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-003.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-007.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-008.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-009.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-001.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-002.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-005.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-007.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-001.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-004.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-005.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-007.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-001.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-004.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-006.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-007.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-008.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-009.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r5-1）
- 初めて訳すのは、上の19問。**あとの9問は、下の「直す所」だけを直す**（ほかの欄は変えない。`status` は `draft` のまま。手順は「7」の「直しの指示書のとき」）
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-3.1-005` | question | 要修正 | Weeks later, reviewers sometimes need to know which passage of which policy supported an answer, as it was worded when the answer was given.（英文を直した） | レビュー担当者が数週間後に、どの規程のどの一節が回答の根拠だったのかを、その当時の規程の文言で尋ねることがあります。 | 「数週間後に、レビュー担当者が、どの規程のどの一節が回答の根拠だったのかを、回答した時点の文言で知る必要が生じることがあります。」 |
| 2 | `ccdvp-og-2.3-007` | b.text | 要修正 | so that the API never receives a field without its matching header value | API が対応するヘッダーの値のないフィールドを決して受け取らないようにする | 「対応するヘッダーの値のないフィールドを、API が決して受け取らないようにする」（「API が対応する」と読めるため） |
| 3 | `ccdvp-og-3.1-001` | explanation | 要修正 | Trace each step from the side that runs it, and use opaque identifiers, because identifiers are exported even when prompts and responses are not. | …識別子はエクスポートされるため、各ステップを実行する側でトレースし、意味を読み取れない識別子を使います。 | 「各ステップは、それを実行する側でトレースします。識別子は、プロンプトと応答をエクスポートしない場合でもエクスポートされるため、意味を読み取れないものを使います。」 |
| 4 | `ccdvp-og-3.1-005` | b.note | 任意 | A document index counts only within its own request | 文書のインデックスが数える範囲は、そのリクエスト内だけなので | 「文書のインデックスは、そのリクエストの中でだけ通用する番号なので」 |
| 5 | `ccdvp-og-3.1-005` | a.note | 任意 | but citations do not return it | 引用にはその内容が返されないため | 「引用ではその内容が返されないため」 |
| 6 | `ccdvp-og-3.1-005` | b.text | 任意 | the policy that its index points to | 引用された文と、そのインデックスが指す規程の | 「引用された文と、引用のインデックスが指す規程の」 |
| 7 | `ccdvp-og-3.1-005` | d.text | 任意 | repeat the search | 検索を繰り返して | 「同じ検索をもう一度実行して」 |
| 8 | `ccdvp-og-2.3-003` | question | 任意 | calls Claude with tools from a remote MCP server | リモート MCP サーバーのツールを使って Claude を呼び出します | 「リモート MCP サーバーのツールを渡して Claude を呼び出します」（ほかの修飾語は残す） |
| 9 | `ccdvp-og-2.3-005` | question | 任意 | An agent calls Claude with tools to update records. | 記録を更新するためにツールを使って Claude を呼び出します | 「エージェントが、記録を更新するためのツールを渡して Claude を呼び出します」 |
| 10 | `ccdvp-og-2.3-005` | question | 任意 | two changes together: a newer model, and a system prompt rule, unrelated to the model, about the layout of the agent's final report | 新しいモデルと、…ルールを、同時にリリースする計画です | two changes を落とさない：「チームは2つの変更を同時にリリースする計画です。1つは新しいモデルで、もう1つは、エージェントの最終レポートのレイアウトを定めるシステムプロンプトのルールです。」（unrelated to the model も残す） |
| 11 | `ccdvp-og-2.3-004` | question | 任意 | They finish with the `stop_reason` `end_turn` | `stop_reason` は `end_turn` で終わりますが | 「これらのリクエストは `stop_reason` が `end_turn` で終わりますが」 |
| 12 | `ccdvp-og-2.3-004` | d.text、d.note | 任意 | effort level / default / levels | effort の水準／既定の水準／各水準 | 「effort のレベル」「既定のレベル」「各レベル」（この問題の全部の欄でそろえる） |
| 13 | `ccdvp-og-2.3-008` | c.text | 任意 | Have production load a fixed version number | 本番環境では固定のバージョン番号で読み込み | 「本番環境では固定のバージョン番号を指定してプロンプトを読み込み」 |
| 14 | `ccdvp-og-2.3-008` | c.note | 任意 | a release becomes a deliberate step | リリースは意図的に行う段階になり | 「リリースは意図して行う作業になり」 |
| 15 | `ccdvp-og-2.2-007` | question | 任意 | the same invalid-request error | 同じ無効なリクエストのエラー（invalid-request エラー）で | 「「無効なリクエスト」という同じエラー（invalid-request エラー）で」 |
| 16 | `ccdvp-og-2.2-009` | question | 任意 | The assistant will soon open to more users. | アシスタントはまもなく利用者を増やします。 | 「アシスタントは、まもなくより多くのユーザーに公開されます。」 |
| 17 | `ccdvp-og-2.2-009` | question | 任意 | spread … evenly over every minute | すべての分に均等に割り振り | 「1日のすべての1分間に均等に割り振り」 |
| 18 | `ccdvp-og-2.2-009` | c.text | 任意 | the measured tokens per request | リクエストあたりの実測したトークン数 | 「実測したリクエストあたりのトークン数」 |
| 19 | `ccdvp-og-2.2-009` | explanation | 任意 | measured use per request | リクエストごとの実測した使用量 | 「実測したリクエストあたりの使用量」 |

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r5-1 | | | | | |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
