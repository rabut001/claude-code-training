# codex-284：Claude Certified Developer – Professional の和訳（残りの8回目：8章と、6回目の直し）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`d6aee06abbde933226d30662432fe327426c1a73`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d8/ccdvp-og-8.1-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-004.json
data/questions/ccdv-p/d8/ccdvp-og-8.1-005.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.3-004.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-001.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-004.json
data/questions/ccdv-p/d8/ccdvp-og-8.4-005.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-007.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-004.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-008.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-004.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-003.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-007.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-003.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r8-1）
- 初めて訳すのは、上の15問。**あとの9問は、下の「直す所」だけを直す**（ほかの欄は変えない。`status` は `draft` のまま。手順は「7」の「直しの指示書のとき」）
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-6.1-001` | c.note | 要修正 | independent calls would miss the batch discount | 独立した呼び出しではバッチの割引を受けられません | 「…量が少なく、独立した呼び出しなのに、バッチの割引を受けないことになります。」（今の訳は、独立した呼び出しは割引の対象外と読め、b の note と逆になる） |
| 2 | `ccdvp-og-7.1-007` | question、c.note | 要修正 | allows or blocks it / unauthorized ones / calls that the first review allowed | その呼び出しを許可またはブロックします／許可されていない呼び出しを陽性として／最初のレビューで許可された呼び出し | allow（レビュー役の判定）と authorize（ユーザーが認めたか）を分ける。「許可されていない」は残し、allow の側を変える：「その呼び出しを通すか、ブロックするかを判定します」／c.note「偽陰性は、最初のレビューが通した呼び出しなので、…」 |
| 3 | `ccdvp-og-7.1-007` | c.note | 任意 | a second look at blocked calls never sees them | 偽陰性を見ることはまったくありません | 「ブロックされた呼び出しを見直しても、偽陰性の呼び出しが見直されることは決してありません」 |
| 4 | `ccdvp-og-7.1-004` | question | 要修正 | package registries | パッケージレジストリ | 「パッケージレジストリー」（`docs/translation-guide.md` の「4」）。`docs/glossary.md` の新しい行も合わせて直す |
| 5 | `ccdvp-og-6.2-008` | question | 任意 | Only the first request after each quiet period exceeds it | リクエストのない時間帯のあと、最初の1件だけが目標を超えます | 「リクエストのない時間帯のあとは毎回、最初の1件だけが目標を超えます」（each を落とさない） |
| 6 | `ccdvp-og-6.2-008` | b.text | 任意 | Traffic returned as a burst of requests, before any of them had written … | どのリクエストも…書き込まないうちに、トラフィックが急増してリクエストが集中した | 「どのリクエストも指示をキャッシュに書き込まないうちに、戻ってきたトラフィックでリクエストが一度に集中した」 |
| 7 | `ccdvp-og-6.1-004` | a.note | 任意 | Escalated letters already do no worse than before | すでに以前より悪くなっていません | 「大きいモデルに回された手紙の誤り率は、今の時点で以前より悪くありません。」 |
| 8 | `ccdvp-og-6.2-003` | explanation | 任意 | Streaming lets a reader start sooner | 読み手がより早く読み始められる状態にしますが | 「ストリーミングを使うと、読み手はより早く読み始められますが、Claude がより早く書き終わるわけではありません。」 |
| 9 | `ccdvp-og-6.2-007` | question | 任意 | Traces show long thinking before almost every step, and repeated checks of work that the agent has already confirmed | ほぼすべてのステップの前に長く思考し、エージェントがすでに確かめた作業を繰り返し確認しています | 「エージェントは、ほぼすべてのステップの前に長く思考し、すでに確かめた作業を繰り返し確認しています」（だれが確認するかを書く） |
| 10 | `ccdvp-og-7.1-003` | d.text | 任意 | Configure the hook to block on failure | 失敗時にブロックする設定をフックに行う | 「…、失敗時にブロックする設定をフックに加える」 |
| 11 | `ccdvp-og-6.2-006` | b.text | 要修正 | Keep one effort setting on all requests, and set effort in system messages added to the conversation: lower for easy turns, then back up.（英文を直した） | リクエストの effort の設定はそのままにし | 「effort の設定はすべてのリクエストで同じにし、会話に追加するシステムメッセージで effort を設定して、…」（後半は今のまま） |

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r8-1 | | | | | |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|

英文についての申し送り（英文は直さない）：

- なし
