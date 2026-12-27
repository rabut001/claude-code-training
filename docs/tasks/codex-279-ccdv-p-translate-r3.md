# codex-279：Claude Certified Developer – Professional の和訳（残りの3回目：2.2 の後半、2.3、2.4、3.1 の一部と、1回目の直し）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`86a370763934a787918beed5b81a87877da283c7`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.2-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-008.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-009.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-008.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-009.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-007.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-001.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-002.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-003.json
data/questions/ccdv-p/d3/ccdvp-og-3.1-005.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-008.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-001.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-005.json
data/questions/ccdv-p/d1/ccdvp-og-1.2-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-009.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r3-1）
- 初めて訳すのは、上の18問。**あとの12問は、下の「直す所」だけを直す**（ほかの欄は変えない。`status` は `draft` のまま。手順は「7」の「直しの指示書のとき」）
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-1.1-007` | d.note | 要修正 | so no subagent is challenged while it is still working | 作業中のサブエージェントが異議を唱えられることはありません | 「作業中のサブエージェントに対して異議が唱えられることはありません」（「唱えることができない」と読めるため） |
| 2 | `ccdvp-og-1.2-004` | d.text | 要修正 | Have each new worker resume the interrupted sessions at startup | 新しいワーカーが起動時に中断されたセッションをそれぞれ再開する | 「新しいワーカーがそれぞれ、中断されたセッションを起動時に再開する」（「起動時に中断された」と読めるため） |
| 3 | `ccdvp-og-1.2-008` | c.text | 要修正 | strict memory and time limits that stop it before the container fails | コンテナが機能しなくなる前に生成されたコードを停止する、厳しいメモリーと時間の制限を設け、別のプロセスでそのコードを実行する | 「生成されたコードを別のプロセスで実行し、コンテナが機能しなくなる前にそのコードを停止する、厳しいメモリーと時間の制限を設ける」 |
| 4 | `ccdvp-og-1.2-001` | question | 要修正 | Which TWO changes together let a session continue on the new host as it was? | 2つを合わせると、…続けられる変更を選んでください。（2つ選択） | 「合わせて行うと、新しいホストでセッションを元の状態のまま続けられる変更を2つ選んでください。（2つ選択）」（`translation-guide.md` の「2」の形） |
| 5 | `ccdvp-og-1.3-004` | question | 任意 | many turns spent writing the note and rereading the same sources | メモの作成と同じ資料の読み直しに多くのターンを費やしています | 「メモを書くことと、同じ資料を読み直すことに、多くのターンを費やしています」 |
| 6 | `ccdvp-og-1.2-002` | question、a.note、b.text | 任意 | the script's changes / its changes | スクリプトの変更 | 3か所とも「スクリプトによる変更」（スクリプト自体を書き換えたとも読めるため） |
| 7 | `ccdvp-og-1.3-001` | a.text | 任意 | with a separate list of topic calls for each class of contract set | 契約書一式の分類ごとに別のトピックの呼び出し一覧を用意し | 「契約書一式の分類ごとに、トピックの呼び出し一覧を別々に用意し」 |
| 8 | `ccdvp-og-1.3-001` | question | 任意 | merges the findings | 調査結果をまとめます | 「調査結果を統合します」（b の「統合の前に」とそろえる） |
| 9 | `ccdvp-og-1.3-005` | d.text | 任意 | A small loop in the backend that calls the Messages API directly and runs the two tools itself. | …自分で実行する、バックエンド内の小さなループ | 「Messages API を直接呼び出し、2つのツールを自分で実行する小さなループを、バックエンド内に置く構成」（ほかの3つと結びをそろえる。正解だけ形が違うため） |
| 10 | `ccdvp-og-1.3-005` | d.note | 任意 | decide what goes into every request | すべてのリクエストに何を入れるかを決める | 「リクエストごとに、何を入れるかを決める」 |
| 11 | `ccdvp-og-1.2-003` | c.text | 任意 | make a new worker obtain the lock before it resumes the run | 新しいワーカーがその実行を再開する前にロックを取得する | 「新しいワーカーには、その実行を再開する前にロックを取得させる」 |
| 12 | `ccdvp-og-1.2-003` | a.text | 任意 | so that a resumed run can see every request already opened | 再開した実行がすでに作成された依頼をすべて確認できるように | 「再開した実行が、すでに作成された依頼をすべて確認できるように」（読点） |
| 13 | `ccdvp-og-1.1-009` | b.text | 任意 | save its specifications again if any of them are missing | 自分の仕様が1つでも欠けていれば、それらの仕様を保存し直す | 「自分の仕様が1つでも欠けていれば、自分の仕様を保存し直す」 |
| 14 | `ccdvp-og-1.2-008` | b.text | 任意 | so that generated code can no longer exhaust their memory | 生成されたコードがループとログのメモリーを使い切れなくなるように | 「…使い切ることがなくなるように」 |
| 15 | `ccdvp-og-1.1-002` | c.text | 任意 | A majority vote can overrule a correct objection | 多数決では正しい異議を覆せるため | 「多数決では正しい異議が覆されることがあるため」 |
| 16 | `ccdvp-og-1.1-006` | b.text | 任意 | Set low limits … so that a subagent beyond either limit cannot start. | どちらかの制限を超えるサブエージェントが起動できないように、SDK で…制限を設定する | 「SDK で入れ子の深さとサブエージェントの同時実行数に低い制限を設定し、どちらかの制限を超えるサブエージェントは起動できないようにする」（ねらいを後に置く。`translation-guide.md` の「2-1」） |

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r3-1 | 完了 | 30問（初訳18問・指定修正12問。1つ選ぶ27問・複数選ぶ3問） | 0.494／0.476（差 +3.8%、目安内） | 5/27（18.5%）／1/27（3.7%）（約 +14.8ポイント、目安内） | 全問 `draft`。初訳は全欄、既訳は指定の18欄を英文と照合。16項目とも案のとおり。用語表に7項目追加。残した目安の外れなし。判断・検証は下記。 |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | 異議を唱えられる側がサブエージェントだと明示。指定欄のみ。 |
| 2 | 案のとおり | 「起動時に」を再開にかけ、中断の時点と区別。指定欄のみ。 |
| 3 | 案のとおり | コードを別プロセスで実行することと、制限で停止する順序を明示。指定欄のみ。 |
| 4 | 案のとおり | 2つを合わせて行う条件を残し、複数選択の問いの定型に修正。指定欄のみ。 |
| 5 | 案のとおり | メモを書くことと資料を読み直すことを並列にした。指定欄のみ。 |
| 6 | 案のとおり | スクリプトが行った変更だと分かる形にした。指定の question・a.note・b.text の3欄のみ。 |
| 7 | 案のとおり | 分類ごとに呼び出し一覧を別々に用意する意味を明示。指定欄のみ。 |
| 8 | 案のとおり | merges を「統合」とし、既存の b の訳とそろえた。指定欄のみ。 |
| 9 | 案のとおり | Messages API・2つのツール・独自の実行・バックエンド内の小さなループを保ち、結びを構成にそろえた。指定欄のみ。 |
| 10 | 案のとおり | リクエストごとに内容を決める意味を明示。指定欄のみ。 |
| 11 | 案のとおり | 新しいワーカーにロックを取得させる意味を明示。指定欄のみ。 |
| 12 | 案のとおり | 「実行が」のあとに読点を追加。指定欄のみ。 |
| 13 | 案のとおり | 保存し直す対象を自分の仕様と明示。指定欄のみ。 |
| 14 | 案のとおり | コードがメモリーを使い切る事態が起きなくなる意味にした。指定欄のみ。 |
| 15 | 案のとおり | can の可能性を「覆されることがある」で表した。指定欄のみ。 |
| 16 | 案のとおり | SDK に設定する制限を先に置き、so that のねらいを後に置いた。指定欄のみ。 |

### 作業内容・判断

- 一覧の順に18問を初めて訳し、そのあと12問の指定された16項目（18欄）を直した。指定外の既訳の欄は変更していない。全30問の `ja.status` は `draft`。ドロップダウンと「注意」の受け渡しはなし。
- 初訳の全欄と指定修正欄を英文と並べて読み直した。制約・比較・程度の表現を保ち、申し送りにある、問題文で説明してはいけない原因や仕組みは補っていない。修正案と英文の食い違いはなかった。
- 2.3-004 の question に補った「4つ」は、英文に数値がないため削除した。設定しているフィールドの列挙と only の意味は保持している。
- 選択肢の長さの初回確認では、正解が最長になる割合の増加が約 +19ポイントだった。該当する全選択肢を再照合し、2.3-001 の c の重複する表現を「新旧両方の形」「古い形は…削除する」と整理した。新旧両方の受け付け・一覧に載せるのは新しい形だけ・古い形の呼び出しが来なくなってから削除する、という3条件は維持した。長さに合わせるための情報の加除はしていない。最終結果は上表のとおりで、残した目安の外れはない。
- OAuth のフロー名は申し送りどおり client credentials フロー・authorization code フローとした。3.1-001 の opaque identifiers は「意味を読み取れない識別子」とし、内容や個人情報を識別子に含めない文脈に合わせた。
- 用語表に7項目追加：load balancer、refresh token、client credentials flow / authorization code flow、prompt store、metadata、trace context、opaque identifier。
- 作業開始時のフォルダーとブランチは指示どおりで、未コミット変更はなかった。この指示書の前回実行による未完了の変更は見つからなかった。`app/ccdv-p-batches` を取り込み、取り込み済みコミット `babb0793` を変更範囲の比較基準にした。

### 検証

- `./dev translate check docs/tasks/codex-279-ccdv-p-translate-r3.md`：30問、指摘0件。長さの目安は上表のとおり。
- `./dev check`：315テスト成功、データ検証・ビルド成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：終了コード0、エラー0件、警告138件（前回 codex-278 と同数）。英文・計画は変更していない。
- 取り込み済みコミットの JSON と比較し、新規18問は `ja` のみ、既訳12問は指定の18欄のみを変更したことを確認した。全30問が `draft` で、ほかの150問と、問題の `ja` 以外（`supplement` を含む）は変更なし。変更ファイルは指定の30問・この指示書・用語表だけ。
- `git diff --check`：成功。

英文についての申し送り（英文は直さない）：

- なし
