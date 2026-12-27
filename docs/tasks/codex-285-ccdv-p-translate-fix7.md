# codex-285：Claude Certified Developer – Professional の和訳を直す（残りの7・8回目の指摘と、表記の統一）

- 状態：完了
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
| 1 | 案のとおり | question の「1件当たり」を「あたり」に統一。 |
| 2 | 案のとおり | question の「1リクエスト当たり」を「あたり」に統一。 |
| 3 | 案のとおり | question の「クエリ結果」を「クエリー結果」に統一。 |
| 4 | 案のとおり | question の「実行1回当たり」を「あたり」に統一。 |
| 5 | 案のとおり | c.text の「1分当たり」を「あたり」に統一。 |
| 6 | 案のとおり | question・c.text の「1分当たり」を「あたり」に統一。 |
| 7 | 案のとおり | question・c.text の「1分当たり」を「あたり」に統一。 |
| 8 | 案のとおり | c.note の「1分当たり」を「あたり」に統一。 |
| 9 | 案のとおり | question の「1時間当たり」を「あたり」に統一。 |
| 10 | 案のとおり | c.text・c.note の「クエリ」を「クエリー」に統一。 |
| 11 | 案のとおり | d.note の「1秒当たり」を「あたり」に統一。 |
| 12 | 案のとおり | d.text で、ほかのセッションに届くものをメールの内容と明示。 |
| 13 | 案のとおり | c.text で、後のリリースが新しいバージョンのリリースであることを明示。 |
| 14 | 案のとおり | explanation で、説明文がほかのサーバーのツールの使い方を左右する関係を動詞で表現。 |
| 15 | 案のとおり | d.text で管理する対象を悪意あるサイトの一覧と明示。後半の理由は維持。 |
| 16 | 案のとおり | question の it はリリースを指すため、影響する主体を「そのリリース」と明示。 |
| 17 | 案のとおり | question で、分類器の審査対象がエージェントのツールの結果であることを明示。 |
| 18 | 案のとおり | question・e.note の posted を、キーを外部に送る文脈に合わせて「送信」に統一。 |
| 19 | 案のとおり | d.text で保存する判断の内容と、設定を読み込むディレクトリとの対応を明示。 |
| 20 | 案のとおり | a.note で、ツール呼び出しより前の実行は確認の対象にならないという仮定を保持。 |
| 21 | 案のとおり | b.text の管理主体を「サービスのチームが」と表現。 |
| 22 | 案のとおり | c.text で、レポートを調べるのは仕込まれた指示の兆候であり、レポートに指示が仕込まれた意味にはしない。 |
| 23 | 案のとおり | question で、認証情報は各リクエストに使われたもの、ほかのホストはプロキシの許可先以外と明示。 |
| 24 | 案のとおり | d.note で、許可リストに載ったホストに接続できるという関係を動詞で表現。 |
| 25 | 案のとおり | d.text・d.note の audience を「トークンの対象（audience）」とし、利用先のサービスを示す語と明示。 |
| 26 | 案のとおり | c.note を同じ問題のほかの欄に合わせて「ID 情報」に統一。 |
| 27 | 案のとおり | question の and にない逆接を除き、操作を選べることと既定の組み合わせであることを2文に分離。 |
| 28 | 案のとおり | a.text で、キーを付けるのがプロキシである関係を関係節にまとめ、ねらいは維持。 |
| 29 | 案のとおり | c.text は同じキーの再保存、d.text は新しいキーの保存とし、どちらもセッション用と明示。 |
| 30 | 案のとおり | b.text で追加するスコープと拒否時の提示主体を明示。d.text は「前に」がツール呼び出しにかかる語順に変更。 |
| 31 | 案のとおり | c.text で、編集するエージェントと、その内容を見る各エージェントを区別。 |
| 32 | 案のとおり | question で文頭の「Claude は」を残し、英文にない「自身が」の強調を除去。 |
| 33 | 案のとおり | b.text で、試行先で見逃しがないと分かった時点を示し、以前は見逃していたとの含みを除去。 |
| 34 | 案のとおり | d.text の lucky guesses を「まぐれ当たり」と表現。数の「あたり」の統一とは別の語。 |
| 35 | 案のとおり | a.note・explanation で、そのルールを書く元になった事例・不具合との関係を明示。 |
| 36 | 案のとおり | question の「1件のプルリクエスト当たり」を「あたり」に統一。 |
| 37 | 案のとおり | a.text で、変更されたコードを調べたあとに判定を返す順番を明示。 |
| 38 | 案のとおり | b.text で、管理するファイルを先に示し、そのファイルを判定モデルが確かめるねらいを後置。 |
| 39 | 案のとおり | d.note で、報告を長くしても Claude の発言にすぎないことを明示。 |
| 40 | 案のとおり | c.text で、障害終了後の再登録を先に示し、配信の「その時点」が再登録の時点と分かる語順に変更。 |
| 41 | 案のとおり | explanation の signal を「知らせ」とし、page の訳「通知」と区別。 |
| 42 | 案のとおり | question で、登録先のマシンと確認済みのサーバーの名前を分けて表現。 |
| 43 | 案のとおり | b.text の checks を「検査」とし、reviewed の「確認済み」と区別。 |
| 44 | 案のとおり | a.note の managed source を explanation と同じ「管理された設定元」に統一。 |
| 45 | 案のとおり | c.text で「古い」が控えを修飾する語順に変更。 |
| 46 | 案のとおり | explanation で、既定で設定元をまとめて使わないことを表現。 |
| 47 | 案のとおり | question で、リクエストが正常に処理されることを表現。 |
| 48 | 案のとおり | c.text で、起動時に最新の設定が届くまで待たせることを表現。 |
| 49 | 案のとおり | c.note は取り込み後の英文を確認し、and を理由にせず2文で表現。 |
| 50 | 案のとおり | c.text で、送られるのが MCP の接続イベントであることを先に明示。 |
| 51 | 案のとおり | question・a.text・d.text の evaluation suite を用語集に合わせて「評価セット」に統一。 |

英文についての申し送り（英文は直さない）：

- なし


実施・確認の記録：

- 前回の未コミットの変更はなし。`content/ccdv-p-translate` で `app/ccdv-p-batches` を取り込み、34問・51件を1バッチで修正した。対象の `ja` と本指示書の状態・作業メモだけを変更し、全34問の `ja.status` は `draft`。表にない欄の追加修正なし。新しい訳語の追加なし。
- 全51件を英文と照合し、案のとおり反映した。判断を保留した点、英文についての追加の申し送りはなし。
- Docker はソケットへの接続が権限エラーになり、`./dev check` を実行できなかった。AGENTS.md の例外に従い、以下の Python コマンドを Linux 側で直接実行した。
- `python3 tools/author_translate.py check docs/tasks/codex-285-ccdv-p-translate-fix7.md`：34問を確認。1つ選ぶ31問の長さ比は正解0.509／誤り0.498、差+2.3%（目安±6%内）。正解が最長は日本語7/31、英語6/31、+3ポイント（目安+15以内）。目安の外れはなし。
- 同検査の指摘1件は `ccdvp-og-8.2-003` の d.note の既存表現「正しかったかどうか」に含まれる「しか」の誤検出。英文にない限定ではなく、この欄は修正対象外なので直していない。
- `./dev check` と同じ順の `python3 tools/validate.py --errors-only`、`python3 -m unittest discover -s tests`、`python3 tools/validate.py`、`python3 tools/build.py` はすべて成功（315テスト合格、データ検証OK、ビルド成功）。
- `python3 tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、警告138件。問題数・分野別の配分は180問の計画と一致。
- 取り込み直後のコミットとの比較で、問題データの変更は一覧の34問の `ja` のみであることを確認。英語・正解・補足などの変更はなし。


前回終了時の再開位置・未コミットの変更（今回引き継ぎ済み）：

- 和訳34問・表の全51件の反映と検証は完了。上記の34問の `ja` と本指示書の状態・作業メモの未コミットの変更は、この実行が残したもの。再開時に止まる理由にしない。
- `git add` と `git commit` は、Git 管理領域 `/home/rabut/repos/claude-code-training/.git/worktrees/claude-code-training.codex/` が読み取り専用のため、`index.lock` を作成できず失敗した。コミットは作られていない。
- 残作業は、本指示書の状態を「完了」にし、上記35ファイルを1バッチとしてコミットすること。問題データをさらに変えなければ、和訳と検証のやり直しは不要。push と、指定ブランチ以外のマージはしない。

再開後の実施・確認の記録（2026-12-27）：

- 前回の作業メモにある35ファイルの変更を引き継いだ。`git merge --no-edit app/ccdv-p-batches` は `Already up to date.`。問題データの追加修正はなく、指示書の状態を「完了」に更新した。
- 今回は Docker と Git 管理領域への書き込みが利用できたため、コンテナで所定の確認を実施した。
- `./dev check`：315テスト合格、データ検証OK、ビルド成功。
- `./dev translate check docs/tasks/codex-285-ccdv-p-translate-fix7.md`：34問を確認。長さ比の差+2.3%、正解が最長となる割合の増加+3ポイントで、目安の外れなし。指摘1件は上記と同じ「正しかったかどうか」の誤検出。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、既存の警告138件。
- `git diff --check` は問題なし。対象の34問と本指示書を1バッチとしてコミットする。英文についての申し送り、判断の保留、未対応の修正はなし。
