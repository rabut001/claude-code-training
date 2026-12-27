# codex-279：Claude Certified Developer – Professional の和訳（残りの3回目：2.2 の後半、2.3、2.4、3.1 の一部と、1回目の直し）

- 状態：未着手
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
| r3-1 | | | | | |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
