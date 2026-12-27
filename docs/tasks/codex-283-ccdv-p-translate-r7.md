# codex-283：Claude Certified Developer – Professional の和訳（残りの7回目：7.2、7.3 と、5回目の直し）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`eb6625598175f06384fe67ba51831d8f2dc665fd`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d7/ccdvp-og-7.2-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-003.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-004.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-005.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-006.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-007.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-003.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-004.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-005.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-006.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-001.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-002.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-008.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-006.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-007.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-004.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-003.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-007.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-001.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-001.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-003.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-005.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-007.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r7-1）
- 初めて訳すのは、上の13問。**あとの14問は、下の「直す所」だけを直す**（ほかの欄は変えない。`status` は `draft` のまま。手順は「7」の「直しの指示書のとき」）
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-4.2-001` | b.text | 要修正 | Put the previous prompt version back for all users now, and search the saved conversations for the faulty edit later | すべてのユーザーのプロンプトを今すぐ前のバージョンに戻し、後から保存済みの会話で問題のある編集を探す | 「すべてのユーザーに使うプロンプトを今すぐ前のバージョンに戻し、問題のある編集は、保存済みの会話から後で探す」 |
| 2 | `ccdvp-og-4.2-002` | c.text | 要修正 | so that the session goes back to the lists of its agent | セッションがエージェントの一覧に戻るように | 「セッションが、そのエージェントに設定された一覧に戻るように、ツールとサーバーの一覧を空にした更新を送る」 |
| 3 | `ccdvp-og-4.2-008` | question | 要修正 | It then added cases …, each a single customer message about a product from the complaints. The faulty version passed them all | …評価セットに、苦情に出てきた商品についての顧客のメッセージ1件をそれぞれのケースとして追加しました。不具合のあるバージョンも全件に合格し | 「…リグレッション用の評価セットに、ケースを追加しました。新しいケースはそれぞれ、苦情に出てきた商品についての、顧客のメッセージ1件です。不具合のあるバージョンも、これらのケース全件に合格し、…」 |
| 4 | `ccdvp-og-4.2-008` | explanation | 要修正 | a case made from an incident / the one that caused the incident | 障害をもとに作ったケース／障害を引き起こしたバージョン | 「インシデントをもとに作ったケース」「インシデントを引き起こしたバージョン」（用語集） |
| 5 | `ccdvp-og-5.3-006` | c.text | 要修正 | Make the groundedness check stricter, so that every claim in a reply must match a specific passage to count as supported.（英文を直した：sentence → claim） | 返信のすべての文が特定の一節と一致しなければ、裏付けありと数えないようにする | 「返信のすべての主張が特定の一節と一致した場合だけ、裏付けありと数えるようにする」（前半は今のまま） |
| 6 | `ccdvp-og-5.1-007` | a.note | 要修正 | Pass@10 counts a task that succeeds at least once in ten attempts（英文を直した） | （今の訳） | 「10回の試行のうち少なくとも1回成功したタスクを数えます」の意味に合わせる |
| 7 | `ccdvp-og-5.2-004` | d.text | 任意 | Find what the judge rewards but the experts do not on the disputed pairs, such as length, and rule it out in the rubric | 判定が食い違ったペアで、長さなど、採点役が高く評価し、専門家は高く評価しない特徴を見つけ、評価基準でそれを評価の対象から外す | 「判定が食い違ったペアで、長さなど、専門家と違って採点役が高く評価する特徴を見つけ、評価基準で評価の対象から外す」（正解だけ長く目立つため） |
| 8 | `ccdvp-og-4.2-003` | a.text | 任意 | send the application's calls to the second platform until the first recovers | 1つ目のプラットフォームが復旧するまで、アプリケーションの呼び出しを2つ目のプラットフォームに送る | 「新しいプロンプトを維持し、1つ目のプラットフォームが復旧するまで、アプリケーションの呼び出しを2つ目に送る」（正解を短く） |
| 9 | `ccdvp-og-4.2-002` | b.text | 任意 | an update that lists every tool and server the agent needs, without `catalog` | `catalog` を含めず、エージェントが必要とするツールとサーバーをすべて一覧に載せた更新を送る | 「開いたままの各セッションに、`catalog` を除き、エージェントに必要なツールとサーバーをすべて載せた更新を送る」（正解を短く） |
| 10 | `ccdvp-og-4.2-007` | b.text | 任意 | Return Claude's original status and error body from the gateway to the application, instead of the gateway's own | ゲートウェイ独自のものを返す代わりに、Claude の元のステータスとエラー本文を、ゲートウェイからアプリケーションに返す | 「ゲートウェイから、独自のものの代わりに、Claude の元のステータスとエラー本文をアプリケーションに返す」 |
| 11 | `ccdvp-og-5.1-003` | d.text | 任意 | compare its pass rate with that of the version now in production | そのケースの合格率を、今、本番で動いているバージョンでの同じケースの合格率と比べる | 「各ケースを数回実行し、その合格率を、今、本番で動いているバージョンでの合格率と比べる」 |
| 12 | `ccdvp-og-4.2-001` | question | 任意 | Within an hour, users began to report … although every call succeeds | すべての呼び出しは成功しているものの、1時間以内に、重要な手順が抜けた… | 「リリースから1時間以内に、重要な手順が抜けた回答が返るという報告がユーザーから届き始めましたが、呼び出しはすべて成功しています」 |
| 13 | `ccdvp-og-4.2-001` | a.text | 任意 | so that only the edit proven to cause them has to be removed | 原因と証明された編集だけを取り除くことになるように | 「取り除くのが、原因と証明された編集だけになるように」 |
| 14 | `ccdvp-og-4.2-002` | question、explanation | 任意 | In every turn since, these sessions have not called `catalog` / whether the update merges with the old values or replaces them | それ以降のすべてのターンで、…呼び出していませんが／古い値と統合されるのか、それとも置き換えるのか | 「それ以降のどのターンでも、…」／「古い値と統合されるのか、それとも古い値を置き換えるのか」 |
| 15 | `ccdvp-og-5.3-001` | c.text | 任意 | so that common types count in proportion | 多い種類がその比率に応じて集計されるように、…その依頼の種類が… | 「評価点の付いた各会話に、その依頼の種類がトラフィック全体に占める割合で重みを付け、多い種類が比率に応じて集計されるようにする」 |
| 16 | `ccdvp-og-5.2-001` | b.text | 任意 | Move the judge to a more capable model with extended thinking | 採点役を extended thinking を備えた、より高性能なモデルに移し | 「採点役を、extended thinking を備えた、より高性能なモデルに移し」（読点） |
| 17 | `ccdvp-og-5.2-003` | explanation | 任意 | test-retest kappa compares a judge with itself | 採点役自身の判定を比べます | 「同じ採点役の判定どうしを比べます」 |
| 18 | `ccdvp-og-5.2-004` | question、d.note | 任意 | On many pairs / travels with the answer | 多くの回答のペアでは／順番を入れ替えても残る好みは、回答そのものに伴っています | 「回答のペアの多くでは」／「順番を入れ替えても残る好みは、位置ではなく回答そのものに対するものです」 |
| 19 | `ccdvp-og-5.2-005` | explanation | 任意 | Equal output counts | 出力数が同じで | 「出力トークン数が同じで」 |
| 20 | `ccdvp-og-5.2-007` | e.note | 任意 | Labels test a judge only when people decide independently | ラベルが採点役を検証するものになるのは | 「ラベルで採点役を検証できるのは」 |

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r7-1 | 完了 | 新規13問＋修正14問（20件、22欄） | 0.489／0.472（差+3.6%） | 4/22（18.2%）／3/22（13.6%）、差+5ポイント | 目安の外れなし。新規13問を全文、修正14問を指定欄ごとに英文と照合。追加した訳語は下記。 |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | 対象が、全ユーザーに使うプロンプトであることを明確にした。 指定外の欄の変更なし。 |
| 2 | 案のとおり | エージェントに設定された一覧を指すことを明確にした。 指定外の欄の変更なし。 |
| 3 | 案のとおり | 追加した各ケースの単位と、合格した対象を明確にした。 指定外の欄の変更なし。 |
| 4 | 案のとおり | 用語集の incident にそろえた。 指定外の欄の変更なし。 |
| 5 | 案のとおり | 英文の sentence → claim を「主張」に反映した。must match … to count の必須条件を「場合だけ」で保った（機械チェックの指摘1件はこの条件に対応）。 指定外の欄の変更なし。 |
| 6 | 案のとおり | 英文の at least once に合わせて「少なくとも1回」を反映した。 指定外の欄の変更なし。 |
| 7 | 案のとおり | 主語と比較の関係を保って短くした。 指定外の欄の変更なし。 |
| 8 | 案のとおり | 2つ目がプラットフォームを指すことは明らかなため、重複を省いた。 指定外の欄の変更なし。 |
| 9 | 案のとおり | 除外対象と、必要なツール・サーバーをすべて列挙する条件を保って短くした。 指定外の欄の変更なし。 |
| 10 | 案のとおり | 返す主体と内容が読み取りやすい語順にした。 指定外の欄の変更なし。 |
| 11 | 案のとおり | 各ケースの合格率の比較であることを保って、重複を省いた。 指定外の欄の変更なし。 |
| 12 | 案のとおり | リリースからの時間と、呼び出しは成功しているという対比を明確にした。 指定外の欄の変更なし。 |
| 13 | 案のとおり | only の限定対象を保ち、自然な語順にした。 指定外の欄の変更なし。 |
| 14 | 案のとおり | 全ターンでの否定と、置き換える対象を明確にした。question、explanation を修正。 指定外の欄の変更なし。 |
| 15 | 案のとおり | 重み付けの対象を先に述べ、ねらいの指す対象を明確にした。 指定外の欄の変更なし。 |
| 16 | 案のとおり | 読点を加え、修飾の境目を明確にした。 指定外の欄の変更なし。 |
| 17 | 案のとおり | 同じ採点役の判定どうしの比較とした。 指定外の欄の変更なし。 |
| 18 | 案のとおり | question の語順と、d.note の好みの対象を明確にした。 指定外の欄の変更なし。 |
| 19 | 案のとおり | 出力トークン数と明記した。 指定外の欄の変更なし。 |
| 20 | 案のとおり | 検証できる条件を自然な日本語にした。 指定外の欄の変更なし。 |

英文についての申し送り（英文は直さない）：

- なし

作業・検証の記録：

- 開始時のブランチは `content/ccdv-p-translate`、未コミット変更なし。`app/ccdv-p-batches` の `943eb4b4` を取り込み、手順書を読み直して着手した。
- 新規13問と修正14問の `ja.status` はすべて `draft`。英文・正解・参照資料・補足は変更しない。
- 訳語を8件追加：workload identity federation、federation rule、service account、identity token、access token、subject（トークンの）、TLS-terminating proxy、red-team exercise。audience は既存の「対象」にそろえた。
- `5.3-006` c.text の「場合だけ」は、英文の必須条件（must match … to count）と指示書の案に対応する。機械チェックの「英文にない『だけ』『しか』」1件は誤検出と判断し、維持した。
- 初回の `./dev translate check` は Docker ソケットへの接続が権限エラーとなったため、許可された `python3 tools/author_translate.py check` で確認した。その後の `./dev check` 再実行では Docker を利用できた。
- Docker で `./dev translate check docs/tasks/codex-283-ccdv-p-translate-r7.md` を再実行して終了コード0。上記の「だけ」1件以外の指摘なし。選択肢の長さは、指示書の全27問中、1つ選ぶ22問で集計。両方の目安内。
- `./dev check` 成功：315テスト、データ検証、ビルドを通過。`./dev py tools/check_ccar_f.py --exam ccdv-p -q` も成功（エラー0件、警告138件）。
- 全27問について、取り込み後の `943eb4b4` と比較し、`ja` 以外に差がないことを確認。修正14問は指定の22欄だけを変更。指示書も「状態」と「作業メモ」以外に差がないことを確認。`git diff --check` 成功。
