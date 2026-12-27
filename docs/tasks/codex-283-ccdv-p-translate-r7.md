# codex-283：Claude Certified Developer – Professional の和訳（残りの7回目：7.2、7.3 と、5回目の直し）

- 状態：未着手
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
| r7-1 | | | | | |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
