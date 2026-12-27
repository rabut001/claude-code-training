# codex-284：Claude Certified Developer – Professional の和訳（残りの8回目：8章と、6回目の直し）

- 状態：完了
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
| r8-1 | 完了 | 新規15問＋直し9問（11項目） | 対象24問累計：0.510／0.515（差 -0.9%）。新規15問：0.511／0.513（差 -0.3%） | 対象24問累計：5/23／6/23（-4ポイント）。新規15問：3/14／4/14（-7ポイント） | 全問 draft。選択肢の密度の目安の外れなし。訳語11件を追加し、package registry の表記を修正。 |

| 直す所の # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | c.note のみ。独立した呼び出しであっても、現行案では割引を受けないという意味に修正。 |
| 2 | 案のとおり | question と c.note。レビューの判定は「通す」、ユーザーによる許可は「許可」のまま区別。 |
| 3 | 案のとおり | c.note。「決して」を残し、見直しの対象に偽陰性の呼び出しが入らないことを明示。 |
| 4 | 案のとおり | question と docs/glossary.md の package registry を「パッケージレジストリー」に統一。 |
| 5 | 案のとおり | question に「毎回」を加え、each を反映。 |
| 6 | 案のとおり | b.text。トラフィックが戻ってきたことと、一度に集中したことを反映。 |
| 7 | 案のとおり | a.note の「結果」を「誤り率」にし、比較の対象を明示。 |
| 8 | 案のとおり | explanation の第1文のみ。読み手が早く読み始められることを自然な文に修正。 |
| 9 | 案のとおり | question のトレースの文のみ。思考と再確認を行う主語を「エージェント」に統一。 |
| 10 | 案のとおり | d.text の「フックに行う」を「フックに加える」に修正。 |
| 11 | 案のとおり | b.text。変更された英文に合わせ、リクエスト間で effort の設定を同じにすることを明示。後半は維持。 |

確認と判断の記録：

- 再開時の未コミット変更はなし。指定どおり content/ccdv-p-translate で app/ccdv-p-batches（d97f15a5）を取り込んで着手。
- 新規15問は一覧順に訳し、各問の英文と日本語を照合。既存9問は表の指定欄だけを修正。全24問の ja.status は draft。
- `./dev translate check docs/tasks/codex-284-ccdv-p-translate-r8.md`：対象24問を確認。数値の候補1件は 8.1-001 の Doubling →「2倍」で、英文の意味と表記規則に合うため維持。新規15問に絞った確認でも、同じ1件のみ。
- 新規訳の判断：8.3-002 の checkout service は、Git の操作と混同しないよう「購入手続きサービス」とした。8.4-005 の migration Skill は申し送りどおり「マイグレーション用の Skill」。説明の補足は加えていない。
- 訳語の追加：port（プログラムの）、worktree、fan-out、webhook、paging service、idle、managed denylist、drop-in directory、migration Skill、query tuning、catch rate。
- `docker info` は接続権限エラーだったが、`./dev` 経由の実行は成功。`./dev check` は315テスト・検証・ビルド成功。`./dev py tools/check_ccar_f.py --exam ccdv-p -q` はエラー0件、警告138件（既存の計画・作問内容に関するもの）。
- 差分の範囲を確認し、問題ファイルは一覧の ja だけ、既存9問は指定欄だけの変更であることを確認。英文・正解・supplement は変更なし。

英文についての申し送り（英文は直さない）：

- なし
