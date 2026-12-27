# codex-281：Claude Certified Developer – Professional の和訳（残りの5回目：4.2、5.1、5.2、5.3 と、3回目の直し）

- 状態：完了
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
| r5-1 | 完了 | 新規19問、既訳9問の指定19項目（重複を除く18欄）を修正 | 0.489／0.451（+8.2%、目安外） | 7／23（30.4%）／3／23（13.0%）、+17.4ポイント（目安外） | 28問とも `draft`。新規19問は全欄、既訳9問は指定された欄だけを英文と照合。選択肢は全問見直し済み。訳語10行を追加。詳しくは下記。 |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | 変更後の英文に合わせ、回答した時点の一節の文言を知る必要があることを明記。question の指定文だけを変更。 |
| 2 | 案のとおり | 「対応する」がヘッダーにかかる語順に変更。b.text だけ。 |
| 3 | 案のとおり | 実行側でのトレースと、識別子を意味の読み取れないものにする理由を分けた。explanation だけ。 |
| 4 | 案のとおり | インデックスがそのリクエスト内でだけ通用する番号であると訳した。b.note だけ。 |
| 5 | 案のとおり | 引用で内容が返されないという意味に整理。a.note だけ。 |
| 6 | 案のとおり | どのインデックスかを明示。b.text だけ。 |
| 7 | 案のとおり | 同じ検索の再実行と訳した。d.text だけ。 |
| 8 | 案のとおり | ツールを呼び出しの手段と読ませない形に変更。OAuth アクセストークンを必要とするリモート MCP サーバー、という修飾は維持。question だけ。 |
| 9 | 案のとおり | 記録更新用のツールを渡す、と訳した。question の指定文だけ。 |
| 10 | 案のとおり | 2つの変更を明示し、「このルールはモデルとは無関係です」も維持。question の指定文だけ。 |
| 11 | 案のとおり | 終了する主体が分析のリクエストであると明示。question の指定文だけ。 |
| 12 | 案のとおり | d.text の「effort の水準」「水準を選ぶ」、d.note の「既定の水準」「各水準」をすべて「レベル」に統一。ほかの欄に「水準」はない。 |
| 13 | 案のとおり | 指定するものがバージョン番号、読み込むものがプロンプトであると明示。c.text だけ。 |
| 14 | 案のとおり | 意図して行う作業と訳した。c.note だけ。 |
| 15 | 案のとおり | エラーの種類をかぎかっこで区切った。question の指定句だけ。 |
| 16 | 案のとおり | より多くのユーザーへの公開と訳した。question の指定文だけ。 |
| 17 | 案のとおり | 1日のすべての1分間と訳し、均等に割り振る単位を明示。question の指定句だけ。 |
| 18 | 案のとおり | 実測したものがリクエストあたりのトークン数である語順に変更。c.text だけ。 |
| 19 | 案のとおり | 実測したものがリクエストあたりの使用量である語順に変更。explanation だけ。 |

選択肢の長さと判断のメモ：

- 上表は指示書の全28問のうち、1つ選ぶ23問の累計。新規19問だけでは、1つ選ぶ16問で正解0.486／誤り0.453（+7.4%、目安外）、正解が最長は日本語4／16・英語3／16（+6.3ポイント、目安内）。既訳9問のうち1つ選ぶ7問では、正解0.494／誤り0.448（+10.3%）、最長は日本語3／7・英語0／7（10問未満なので参考）。
- 正解と誤りのすべての選択肢を英文と並べて見直した。`4.2-001` の b は、重複していた言い回しを整理し、「全ユーザー」「今すぐ前のバージョンに戻す」「後で保存済みの会話から問題の編集を探す」を保った。意味のない加筆・省略による長さの調整はしていない。
- 新規分で日本語だけ正解が最長になるのは `4.2-002`、`4.2-003`、`5.1-007`。それぞれ、開いたままの各セッションと必要なツール・サーバーの全件、アプリケーションの呼び出しと2つのプラットフォーム、すべての試行で成功するタスクが減ることと信頼性の低下を残した結果。誤りの選択肢の条件・理由・目的の省略や、正解への説明の加筆は見つからなかった。
- 既訳分では `2.3-003`、`2.2-007`、`2.2-009` の日本語の正解が最長。前2問の選択肢は今回の直しに含まれない。`2.2-009` の c は語順だけを変更し、文字数は変更していない。指定された直しの範囲を保った。
- `5.1-005` の a は「how many」を「いくつが正しい一節に該当するか」と訳した。割合や適合率という説明は足していない。`5.1-003` の d は、比較対象が本番バージョンでの同じケースの合格率だと読み取れる形にした。
- 用語集に assertion、trajectory／reference trajectory、outcome grader、採点役の calibration、test-retest kappa、disclaimer、answer coverage、retrieval recall、saturation／saturated、pass@k／pass^k の10行を追加した。

確認：

- `./dev translate check docs/tasks/codex-281-ccdv-p-translate-r5.md`：28件、指摘0件。上記の長さの目安外は残す。
- `./dev check`：315テスト、データ検証、ビルドに合格。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：180問、エラー0件、警告138件。
- 一部のヒアドキュメント経由の `./dev py` は Docker ソケットの権限エラーになったため、規定の例外に従い、標準ライブラリーによる JSON の編集・比較は Linux 側の `python3` で実行。上記の指定確認コマンドは Docker で実行できた。

英文についての申し送り（英文は直さない）：

- なし
