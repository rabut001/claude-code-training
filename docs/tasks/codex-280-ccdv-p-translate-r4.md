# codex-280：Claude Certified Developer – Professional の和訳（残りの4回目：3.1 の残り、3.2、3.3、4.1 と、2回目の直し）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`03e64ae5fb959f736b0f53d5640b57b86b85d26e`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d3/ccdvp-og-3.1-007.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-008.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-002.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-003.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-004.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-006.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-001.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-002.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-003.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-004.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-005.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-006.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-001.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-002.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-004.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-005.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-006.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-007.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-010.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-006.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-006.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-009.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-010.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-005.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r4-1）
- 初めて訳すのは、上の19問。**あとの14問は、下の「直す所」だけを直す**（ほかの欄は変えない。`status` は `draft` のまま。手順は「7」の「直しの指示書のとき」）
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-2.2-004` | b.text | 要修正 | Refuse a new question at once if its expected wait would exceed a set limit | 上限を超える場合は、すぐに受け付けないと返す | 「…上限を超える場合は、受け付けられないとすぐに返す」（「すぐに受け付けないと、返す」と読めるため） |
| 2 | `ccdvp-og-2.2-004` | b.note | 要修正 | so limit the wait and refuse early | 待ち時間に上限を設け、早い段階で受け付けないと返します | 「待ち時間に上限を設け、受け付けられないと早い段階で返します」（b.text とそろえる） |
| 3 | `ccdvp-og-1.4-005` | question | 要修正 | cache breakpoints at the end of the system prompt and on the last block | システムプロンプトの末尾と最後のブロックにキャッシュの区切りを設定しています | 「システムプロンプトの末尾と、最後のブロックに、キャッシュの区切りを設定しています」（最後のブロックは、システムプロンプトの中ではない） |
| 4 | `ccdvp-og-2.1-006` | question | 要修正 | one response held a complete tool call with valid input | ある応答に入力も有効な完全なツール呼び出しが含まれていましたが | 「ある応答に、入力が有効で完全なツール呼び出しが1つ含まれていましたが」（「応答に入力」と続けて読めるため） |
| 5 | `ccdvp-og-1.4-003` | question | 要修正 | A task needs only a few of them | 1つのタスクに必要なのは数個のツールですが | 「1つのタスクに必要なのは数個のツールだけですが」（only を落とさない） |
| 6 | `ccdvp-og-1.4-002` | a.text | 任意 | at the start of the user's next message, so that everything before that message stays the same | そのメッセージより前のすべてが同じままになるように、ユーザーの次のメッセージの先頭に…入れる | 「ユーザーの次のメッセージの先頭に新しいモードの規則を入れ、そのメッセージより前のすべてが同じままになるようにする」 |
| 7 | `ccdvp-og-1.4-006` | a.note | 任意 | Every raw record still passes through Claude once before it is cleared | 消去する前に、生のレコードはすべて一度 Claude を通ります | 「生のレコードはすべて、消去される前に、やはり一度 Claude を通ります」 |
| 8 | `ccdvp-og-1.4-006` | d.note | 任意 | every full record still enters the context | すべてのレコードが全体のままコンテキストに入ります | 「どのレコードも、やはり全体がコンテキストに入ります」 |
| 9 | `ccdvp-og-1.4-006` | d.text | 任意 | Have Claude request many records … takes a few requests instead of hundreds | 多数のレコードを並列でリクエストさせる | 後ろを「並列で取得させる」（API へのリクエストと同じ語になるため） |
| 10 | `ccdvp-og-1.4-007` | c.text | 任意 | so that the tool list stays both short and stable for the cache | キャッシュに対してツールの一覧が短く安定した状態を保つように | 「ツールの一覧が短いまま、キャッシュにとっても安定した状態を保つように」 |
| 11 | `ccdvp-og-1.4-007` | d.text | 任意 | finds tools through tool search when it needs them | Claude が必要なときにツール検索でツールを見つけられるように | 「ツールが必要になったときに、Claude がツール検索で見つけられるように」 |
| 12 | `ccdvp-og-2.1-004` | a.text | 任意 | a test call decides when all of them resume | 試しの呼び出しですべての再開時点を決めるように | 「…すべてのワーカーが一斉に止まり、その全員がいつ再開するかを試しの呼び出しで決めるように」 |
| 13 | `ccdvp-og-2.1-004` | c.note | 任意 | The API refills capacity continuously, …, and resending every call together makes another burst | API は…利用枠を補充し、すべての呼び出しを一緒に再送すると、再び集中が起きます | 「API は…継続的に利用枠を補充します。また、すべての呼び出しを一緒に再送すると、再び集中が起きます」（API が再送すると読めるため） |
| 14 | `ccdvp-og-2.1-005` | a.text | 任意 | exceeds the ramp limit for that geography | その地域の使用量の増加速度の制限を超える | 「その地域に対する、使用量の増加速度の制限を超える」 |
| 15 | `ccdvp-og-2.1-005` | b.note | 任意 | returns a 529 `overloaded_error` | 過負荷では529 の | 「過負荷では 529 の」（数字の前後の空きをそろえる） |
| 16 | `ccdvp-og-2.1-006` | c.note | 任意 | nothing in that response should be used | その応答の内容は何も使ってはいけません | 「その応答の内容は何も使うべきではありません」 |
| 17 | `ccdvp-og-2.1-006` | d.note | 任意 | a normal 200 response | 通常の200 の応答 | 「通常の 200 の応答」（空きをそろえる） |
| 18 | `ccdvp-og-2.1-007` | c.text | 任意 | no longer take up space in each new call | 新しい呼び出しのたびに以前のターンが領域を使わなくなるように | 「新しい呼び出しのどれでも、以前のターンが領域を使わなくなるように」 |
| 19 | `ccdvp-og-2.1-009` | question | 任意 | Its requests and tokens per minute stayed far below its limit throughout | その間、1分当たりのリクエスト数とトークン数は、ずっと制限をはるかに下回っていました | 「その間、待機用のモデルの1分当たりのリクエスト数とトークン数は、ずっとその制限をはるかに下回っていました」（どちらのモデルかを落とさない） |
| 20 | `ccdvp-og-2.1-009` | b.note | 任意 | A separate ramp limit caps how fast usage of a model can grow | 別にある使用量の増加速度の制限が、モデルの使用量が増える速さに上限を設けているため | 「レート制限とは別に、使用量の増加速度の制限があり、モデルの使用量が増える速さに上限を設けています。そのため、…」 |
| 21 | `ccdvp-og-2.1-009` | c.text | 任意 | so that every call reserves less of the output tokens per minute | 各呼び出しが1分当たりの出力トークンの枠を予約する量が減るように | 「各呼び出しが予約する、1分当たりの出力トークンの枠が減るように」 |
| 22 | `ccdvp-og-2.1-010` | question | 任意 | each answered with a 529 | それぞれに529 が返った | 「それぞれに 529 が返った」（空きをそろえる） |
| 23 | `ccdvp-og-2.2-003` | c.note | 任意 | covers all its workspaces together | すべてのワークスペースを合わせて適用されるため | 「すべてのワークスペースを合わせた全体に適用されるため」 |
| 24 | `ccdvp-og-2.2-004` | question | 任意 | workers send them in order of arrival | ワーカーが届いた順に、レート制限が許す速さで送ります | 「ワーカーは質問を届いた順に、レート制限が許す速さで送ります」（「ワーカーが届いた順」と読めるため） |
| 25 | `ccdvp-og-2.2-005` | question | 任意 | workers send questions in order of arrival | ワーカーが届いた順に、組織のレート制限が許す速さで質問を送ります | 「ワーカーは質問を届いた順に、組織のレート制限が許す速さで送ります」 |

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r4-1 | | | | | |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
