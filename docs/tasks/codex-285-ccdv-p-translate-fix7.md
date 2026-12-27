# codex-285：Claude Certified Developer – Professional の和訳を直す（残りの7・8回目の指摘と、表記の統一）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`04d171953ab4f1f6e080f9ccdd4dbb5426487457`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.3-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-008.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-009.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-004.json
data/questions/ccdv-p/d3/ccdvp-og-3.2-007.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-009.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-003.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-004.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-005.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-006.json
data/questions/ccdv-p/d7/ccdvp-og-7.2-007.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-003.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-004.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-005.json
data/questions/ccdv-p/d7/ccdvp-og-7.3-006.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-004.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-004.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-005.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-1.3-002` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 2 | `ccdvp-og-1.4-001` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 3 | `ccdvp-og-1.4-001` | 全部の欄 | 任意 | query / queries | クエリ | 「クエリー」（ほかの言葉は変えない） |
| 4 | `ccdvp-og-1.4-008` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 5 | `ccdvp-og-2.1-004` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 6 | `ccdvp-og-2.1-009` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 7 | `ccdvp-og-2.2-003` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 8 | `ccdvp-og-2.2-004` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 9 | `ccdvp-og-3.2-007` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 10 | `ccdvp-og-4.1-009` | 全部の欄 | 任意 | query / queries | クエリ | 「クエリー」（ほかの言葉は変えない） |
| 11 | `ccdvp-og-6.2-001` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 12 | `ccdvp-og-7.2-001` | d.text | 任意 | so that nothing from it can reach other sessions | そこからほかのセッションに何も届かないようにする | 「そのメールの内容がほかのセッションに一切届かないようにする」 |
| 13 | `ccdvp-og-7.2-002` | c.text | 任意 | so that a vendor's later release cannot change the tools it loads | ベンダーが後でリリースしても、読み込むツールが変わらないようにする | 「ベンダーが後で新しいバージョンをリリースしても、読み込むツールが変わらないようにする」 |
| 14 | `ccdvp-og-7.2-002` | explanation | 任意 | can steer how an agent uses other servers' tools | エージェントによるほかのサーバーのツールの使い方を誘導することがある | 「ツールの説明文は、エージェントがほかのサーバーのツールをどう使うかを左右することがあるため、…」 |
| 15 | `ccdvp-og-7.2-003` | d.text | 要修正 | have the fetch tool refuse addresses on a maintained list of malicious sites | 管理している悪意あるサイトの一覧にあるアドレスを、取得ツールに拒否させる | 「結論を受け入れず、悪意あるサイトの一覧を管理し、そこに載っているアドレスを取得ツールに拒否させる。…」（管理するのは一覧） |
| 16 | `ccdvp-og-7.2-004` | question | 任意 | works out which inventory records it affects | 台帳のどのレコードに影響するかを判断して | 「そのリリースが台帳のどのレコードに影響するかを判断して」（英文の it が指すものに合わせる） |
| 17 | `ccdvp-og-7.2-005` | question | 任意 | a classifier screens its tool results for injected instructions | 分類器がツールの結果に注入された指示がないか審査しています | 「分類器が、エージェントのツールの結果を、注入された指示がないか審査しています」 |
| 18 | `ccdvp-og-7.2-005` | question、e.note | 任意 | posted them to an outside address / may already have been posted | 外部のアドレスに投稿しました／すでに投稿されている | 「外部のアドレスに送信しました」「すでに送信されている」 |
| 19 | `ccdvp-og-7.2-006` | d.text | 要修正 | Clear the saved trust decisions …, so that a session cannot load a directory's settings until that directory is trusted | 保存された信頼についての判断を消去し、そのディレクトリが信頼されるまで、セッションがディレクトリの設定を読み込めないようにする | 「各レビューの前に、ディレクトリを信頼するかどうかの保存済みの判断を消去し、ディレクトリが信頼されるまで、セッションがその設定を読み込めないようにする」 |
| 20 | `ccdvp-og-7.2-006` | a.note | 任意 | a check on tool calls would never have seen it | 一度もそのコマンドを検出しません | 「ツール呼び出しを確認しても、そのコマンドが確認の対象になることはなかったはずです」 |
| 21 | `ccdvp-og-7.2-006` | b.text | 任意 | only with configuration that the service's team controls | サービスのチームの管理する設定だけで始まる | 「サービスのチームが管理する設定だけで始まる」 |
| 22 | `ccdvp-og-7.2-007` | c.text | 要修正 | grade the agent's report from each run for signs of a planted instruction | エージェントのレポートに仕込まれた指示の兆候がないか、2つ目のモデルに採点させる | 「実行ごとに、仕込まれた指示の兆候がエージェントのレポートに表れていないか、2つ目のモデルに採点させる」（指示が仕込まれたのは仕入れ先の文書） |
| 23 | `ccdvp-og-7.2-007` | question | 任意 | which credential it used / reach any other host | 使った認証情報を／それ以外のホストに届いたとき | 「各リクエストの本文と、そのリクエストに使われた認証情報を」「プロキシが許可するホスト以外に届いたとき」 |
| 24 | `ccdvp-og-7.2-007` | d.note | 任意 | An allowlist opens a host for every operation and any credential | あらゆる操作と、どの認証情報に対してもホストへの接続を開くため | 「許可リストに載ったホストには、どの操作でも、どの認証情報でも接続できるため、…」 |
| 25 | `ccdvp-og-7.3-002` | d.text、d.note | 要修正 | Add an audience condition to this rule / The audience names the service a token is for | このルールに対象の条件を加え／対象が示すのは | d.text「このルールに、トークンの対象（audience）についての条件を加え、…」、d.note「トークンの対象（audience）が示すのは、利用先のサービスであり、ジョブではありません。…」 |
| 26 | `ccdvp-og-7.3-003` | c.note | 要修正 | still one identity for the whole service | サービス全体で1つの ID です | 「サービスアカウントも、依然としてすべての従業員が共有する、サービス全体で1つの ID 情報です。」（ほかの欄の「ID 情報」とそろえる） |
| 27 | `ccdvp-og-7.3-004` | question | 要修正 | lets customers choose which operations each key allows, and this key has the default set | キーごとに許可する操作を顧客が選べますが、このキーは既定の組み合わせのままです | 「…キーごとに許可する操作を顧客が選べます。このキーは既定の組み合わせのままです。」（英文は and。「が」だと、選ばなかったのが問題だと読めて、答えの手がかりになる） |
| 28 | `ccdvp-og-7.3-004` | a.text | 任意 | a proxy … that adds it to outgoing requests | プロキシが送信するリクエストにキーを付け | 「キーを、エージェントの環境の外にあり、外に送られるリクエストにキーを付けるプロキシに移し、スクリプトがその値を一度も見ないようにする」 |
| 29 | `ccdvp-og-7.3-005` | c.text、d.text | 任意 | then store it in the vault again for the sessions to use / store a newly issued one in the vault for the sessions to use | その後、セッションが使うキーを…再び保存する／セッションが使う新しく発行されたキーを…保存する | c「その後、同じキーをセッション用に認証情報保管庫に再び保存する」、d「…新しく発行されたキーをセッション用に認証情報保管庫に保存する」 |
| 30 | `ccdvp-og-7.3-006` | b.text、d.text | 任意 | add the ones that a rejection names when an operation turns out to need them / before the client calls any tool that deletes data | ある操作にスコープが必要だと分かったときに、拒否で示されたスコープを追加する／クライアントがデータを削除するツールを呼び出す前に | b「ある操作に別のスコープが必要だと分かったときに、サーバーが拒否の際に示したスコープを追加する」、d「データを削除するツールをクライアントが呼び出す前に」 |
| 31 | `ccdvp-og-8.1-003` | c.text | 任意 | so that each one sees the others' edits as soon as they are made | ほかのエージェントの編集を行われた直後に確認できるように | 「ほかのエージェントが編集した内容を、各エージェントがすぐに見られるように」 |
| 32 | `ccdvp-og-8.1-004` | question | 要修正 | reads their reports before choosing the next files | その報告を読んでから、Claude 自身が次のファイルを選びます | 「その報告を読んでから、次のファイルを選びます」（文頭に「Claude は」がある。「自身が」は英文にない強調） |
| 33 | `ccdvp-og-8.2-001` | b.text | 任意 | once no serious bug gets past it there | 重大な不具合を見逃さなくなったら | 「そこで重大な不具合の見逃しがないと分かったら」（今は見逃している、と読めるため） |
| 34 | `ccdvp-og-8.2-001` | d.text | 任意 | so that lucky guesses do not count as catches | 偶然の推測を検出として数えないように | 「まぐれ当たりを検出として数えないように」 |
| 35 | `ccdvp-og-8.2-002` | a.note、explanation | 要修正 | beyond the cases it was written for / on bugs that it was not written for | 作成対象の事例以外にも／作成対象ではなかった不具合で評価します | a.note「そのルールが、元になった事例以外にも効くかどうかを確認できます」、explanation「レビュールールは、そのルールの元になっていない不具合で評価します」（「作成対象の不具合」は「作る不具合」と読める） |
| 36 | `ccdvp-og-8.2-003` | 全部の欄 | 任意 | per minute / per request など | 「1分当たり」「1件当たり」「1回当たり」など | 数の「当たり」を「あたり」にする（ほかの言葉は変えない） |
| 37 | `ccdvp-og-8.3-001` | a.text | 要修正 | so that it inspects the changed code before it returns a verdict | 判定を返す前に変更されたコードを調べるように | 「変更されたコードを調べてから判定を返すように、目標が達成されたかを、より高性能なモデルに判定させる」（今の訳は「判定の前に変更されたコード」と読める） |
| 38 | `ccdvp-og-8.3-001` | b.text | 任意 | so that the model judging the goal can check that file | 目標を判定するモデルがファイルを確かめられるように、… | 「すべてのテストの状態を、リポジトリ内のファイルで Claude に管理させ、目標を判定するモデルがそのファイルを確かめられるようにする」 |
| 39 | `ccdvp-og-8.3-001` | d.note | 任意 | A longer report is still only Claude's statement | 長い報告も、依然として Claude の発言にすぎず | 「報告を長くしても、依然として Claude の発言にすぎず」 |
| 40 | `ccdvp-og-8.3-003` | c.text | 要修正 | Register the endpoint again after each outage for the same event type, so that the events it missed are delivered to it then | 見逃したイベントがその時点で配信されるように、障害のたびに、復旧後、…登録し直す | 「障害が終わるたびに、同じ種類のイベントについてエンドポイントを登録し直し、見逃したイベントがその時点でエンドポイントに配信されるようにする」（「その時点」が指すものを先に書く。after each outage の「あとで」は落とさない） |
| 41 | `ccdvp-og-8.3-003` | explanation | 要修正 | dropped without any signal | 何の通知もなく破棄されます | 「何の知らせもなく破棄されます」（この問題の「通知」は page の訳） |
| 42 | `ccdvp-og-8.4-001` | question | 要修正 | registered there under a reviewed server's name | そのサーバーは、そのマシンで確認済みのサーバーの名前で登録されていました | 「そのサーバーは、確認済みのサーバーの名前で、そのマシンに登録されていました」（「そのマシンで確認済みの」と読めるため） |
| 43 | `ccdvp-og-8.4-001` | b.text | 要修正 | checks each MCP tool call before it runs | 各 MCP ツール呼び出しを実行前に確認し | 「各 MCP ツール呼び出しを実行前に検査し」（reviewed の「確認済み」と分ける） |
| 44 | `ccdvp-og-8.4-002` | a.note | 要修正 | uses only the highest-ranked managed source, here the console, so the full policy must be there | 優先順位が最も高い管理設定元だけを使い、この場合はコンソールです | 「既定では、Claude Code は、管理された設定元のうち優先順位が最も高いもの（この場合はコンソール）だけを使います。そのため、…」（explanation の「管理された設定元」とそろえる） |
| 45 | `ccdvp-og-8.4-002` | c.text | 任意 | an outdated copy of the policy | 古いポリシーの控え | 「ポリシーの古い控え」（古いのは控え） |
| 46 | `ccdvp-og-8.4-002` | explanation | 任意 | Managed sources are not combined by default | 管理された設定元は、既定では合わせられません | 「管理された設定元が、既定でまとめて使われることはありません」（「合わせることができない」と読めるため） |
| 47 | `ccdvp-og-8.4-003` | question | 任意 | their requests to Claude work | Claude へのリクエストは動作しています | 「Claude へのリクエストは正常に処理されています」 |
| 48 | `ccdvp-og-8.4-003` | c.text | 任意 | to make sessions wait for fresh settings at startup | セッションの起動時に新しい設定を待たせる | 「起動時に、最新の設定が届くまでセッションを待たせる」 |
| 49 | `ccdvp-og-8.4-003` | c.note | 要修正 | This setting comes from the console too, and a session that skips the fetch has nothing to wait for.（英文を直した） | この設定もコンソールから届くため、設定の取得を省くセッションは、この設定を待ちません | 「この設定もコンソールから届きます。また、設定の取得を省くセッションには、待つものがありません。」（英文は and で、理由ではない） |
| 50 | `ccdvp-og-8.4-004` | c.text | 任意 | query the MCP connection events instead, since one is sent each time a server connects | サーバーが接続するたびに1件送られるため、エクスポートは… | 「MCP の接続イベントはサーバーが接続するたびに1件送られるため、エクスポートはそのままにして、代わりにそのイベントを問い合わせる」 |
| 51 | `ccdvp-og-8.4-005` | question、a.text、d.text | 要修正 | evaluation suite | 評価スイート | 「評価セット」（用語集。「評価スイート」は 5.1-004 だけの例外） |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
