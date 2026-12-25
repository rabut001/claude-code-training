# 段階5-2：試作の前に要るツール（記録）

- 状態：完了（2026-12-26、Claude Code）
- ブランチ：`app/authoring-tools`（`~/repos/claude-code-training.claude-tools`）。`f40ad3d8` から。push とマージはしていない
- 完了のあとに直したこと：`0193c3af` の `tools/author_review.py` は、字下げした行の5文字目が「.」に置き換わって壊れていた（`./dev check` も `./dev review` も動かない状態）。`9b152289` と照らして全部戻し、テスト291件と E2E 32件の成功を確かめた（`1a640103`）
- 注文：`stage4-2.md` の「4」。もとの決定は `approval-3-2.md` の「4」「6」

## 1. コマンド

`#` は、`stage4-2.md` の「4」の番号。どれも `plan_format` が `2` の試験のためのもの（`author-terms` を除く）。`<ID>` は問題ID のカンマ区切りで、`1.1-001` と略してもよい。

| # | コマンド | 読むもの → 書くもの |
|---|---|---|
| 1 | `./dev review plan-sheets <試験ID> <スキル> --ids <ID>` | 計画 → `.cache/<試験ID>/plan-check/<スキル>/` の用紙3枚。鍵は、となりの `<スキル>-key.json`（確認役が開くフォルダの外） |
| 1 | `./dev review save <用紙のフォルダ> <サブエージェントのID>` → `./dev review plan-show <試験ID> <スキル>` | 返事 → 同じフォルダの `answers.json`。画面には、指摘のある問題と、選択肢だけの当否・理由の内訳だけ。2回目は、どのコマンドにも `--round 2` を付ける（フォルダは `<スキル>-r2`） |
| 2 | `./dev review sheets <試験ID> <B> <回> --ids <ID>` | コミットした問題 → `r<回>/` の `sheet.md`、`options-only.md`、`realism/design.md`、`realism/realism.md` と、鍵1つ（`key.json`） |
| 2 | `./dev review again <試験ID> <B> <回> --ids <ID>` | ④の2回目の用紙 → `realism-2/` の `realism.md` と `key.json` |
| 3 | `./dev codex-sheet <用紙>…` | 用紙の中身 → 用紙ごとの `<用紙の名前>-answers.json`。並べた用紙は同時に動く |
| 4 | `./dev codex-read <依頼>` | この worktree（読むだけ） → 依頼のとなりの `crosscheck-answers.json` |
| 5 | `./dev review save <用紙> <サブエージェントのID か ファイル>` | ④の返事を、サブエージェントの記録ファイルから取り出して保存する |
| 5 | `./dev review show <試験ID> <B> <回>` | `r<回>/` の返事全部 → 画面と `review/realism.json`。画面は、`review/<B>.md` の表の形の1行ずつと、指摘のある問題の中身 |
| 6 | `./dev review verdict <試験ID> <B> <回> pass\|fix\|drop <ID> [--user pending\|ok\|ng] [--note …]` | `review/verdicts.json`（sha256 と、見た「注意」の sha256 は自動） |
| 7 | `./dev codex <指示書>` | 今までどおり。`plan_format` が `2` の試験では、スキル `author-translate` を名指しする |
| 8 | `./dev translate verify <指示書>` | 2つのブランチと、渡したときのコミット → 画面。取り込んではいけないときは終了コード 1 |
| 9 | `./dev translate check <指示書>`（か `<試験ID> --ids <ID,差のID>`） | いまのフォルダの問題と「注意」 → 画面 |
| 10 | `./dev author-page <試験ID>`（`--ids`。関門④は `--translation --ids <ID>`） | 問題の `ja`、「注意」、補足、`review/<B>.md` → `.cache/<試験ID>/user-check/` の `style.html` か `translation.html` |
| 11 | `./dev translate diff <前> <後> <指示書>`（か `<試験ID> --ids …`） | 2つのコミット → 画面 |
| — | `./dev author-terms check [--exam <試験ID>]` | `terms.json` と `supplement` → 違いの一覧 |
| — | `./dev author-terms apply <試験ID> --terms <用語,…> [--write]` | 用語が英文に出る問題の一覧。`--write` で補足を写す |
| — | `./dev py tools/check_skills.py` | スキルのリンク切れ、指す先の節、入口の大きさ（`./dev check` と CI のテストでも同じ確認が動く） |

ファイル：`tools/author_review.py`（1・2・5・6）、`author_translate.py`（8・9・11）、`author_task.py`（指示書を読む）、`author_page.py`（10）、`author_terms.py`、`check_skills.py`。3・4・7 と、git を使う所は `dev`（worktree の `.git` は、コンテナから見えないため）。

## 2. 注文の形から変えた所

| 注文 | 変えた形 | 理由 |
|---|---|---|
| ①②の返事は `answers.json` の `full` と `options_only` | `sheet-answers.json` と `options-only-answers.json` に分ける | ①②③を同時に動かすと、2つが同じファイルに書き、片方が消えることがある |
| ①〜④の鍵を1つに | `r<回>/key.json` 1つ。ただし `realism-2/` だけは別の鍵で、番号も振り直す | 1回目の番号を残すと、「指摘のあった問題」だと確認役に分かる |
| 「注意」の英文の sha も持てるとよい | `verdicts.json` に任意の欄 `doc_gaps`（`{差のID: sha256}`）を足した。英文か、画面に出す資料が変わると「再レビュー」に出る | 手で書き足さなくても気づける。和訳と、確かめた日の変更では戻らない |
| 「避ける訳語」 | `docs/translation-guide.md` で「使わない」と書いてある言い方だけ（`を可能にする`、`せずに済む`、`しなくてよく`、`ようやく`、長音の有無） | もとの `mech.py` の一覧には、CCAR-P だけの訳語が混ざっていた |
| 選択肢の長さ | **バッククォートを除いた文字数**に、比も「いちばん長い」もそろえた（コードの中身は数える） | もとは、比が「コードを除く文字数」、長さが「幅」と「語数」で、3通りあった |

## 3. 決めたことと、守りの動き

- **用紙だけの起動**：`-s read-only` に加えて、シェルなどの道具と Web の検索を切り、`--ignore-rules` を付けた。読むだけの制限は「書けない」だけで、リポジトリは読めてしまうため。用紙に問題ID かリポジトリのパスがあると、起動しない。
- **読むだけの起動**：`--ignore-rules` を付けた。ユーザーの許可の一覧（`git commit`、`./dev` など）にあるコマンドは、制限の外で動くため。
- **上書きしない**：用紙のフォルダか返事がもうあると、エラーにする。
- **黙って合格にしない**：答えていない問題があれば返事を保存しない。`ok` のない確認は「返事の形が違います」と出す。
- **判定**：その回の用紙を作ったあとで問題が変わっていれば、書かない。`user` が `ng` の問題を直して `pass` にすると、`pending` に戻す（もう一度見せるため）。
- **`./dev codex`**（`plan_format` が `2`）：指示書がコミットされていない、形が違う、渡したときのコミットがブランチにないときは、起動しない。
- **取り込む前の確認**：Codex が最後に取り込んだ `app/*` のコミットと比べるので、Codex が取り込んだ分は数えない。自分の側の変更は知らせるだけで、終了コードは 0。
- **`--status`**（`plan_format` が `2`）：「Claude 英文」「Claude 直し」「Claude 直し（控え。和訳から戻ってから）」「Claude 和訳へ出す」「Codex 和訳中」「Claude 和訳の確認」。和訳中かどうかは、`docs/tasks/` の指示書の「状態」が `完了` でないことで見る。
- **`doc_gaps`**：形、ファイルの有無、使われていないファイルは `validate.py`、計画の `gaps` と資料の台帳との突き合わせは `check_ccar_f.py`。ビルドは `app/data/<試験ID>.json` に `doc_gaps` を足す（「注意」のある試験だけ。確認前の訳は入れない）。アプリの画面には出していない。
- **正解に書いた選択肢が問題にないとき**：`check_ccar_f.py` は落ちずに、「正解 z が選択肢にありません」のエラーを出す。

## 4. 足した警告（`plan_format` が `2` の試験だけ）

過去の3試験に、同じ確認を当てて数えた（各180問。`check_ccar_f.py` の出力には出ない）。

| 警告 | CCAR-F | CCDV-F 2612 | CCAR-P 2612 | 決めた形 |
|---|---|---|---|---|
| 選択肢の書き出しが同じ | 13 | 8 | 7 | 先頭3語が、3つ以上で同じとき。2つ以上にすると 59・32・26 |
| 識別子が正解だけにある | 14 | 14 | 1 | 誤りに、バッククォートの識別子が1つもないとき。「誤りにない識別子が正解にある」にすると 57・38・1 |
| 誤りだけの「, so X can」 | 5 | 21 | 2 | そのまま |
| All／None of the above | 0 | 0 | 0 | そのまま |
| 正解の `point` だけに because／so | 7 | 17 | 5 | 正解だけにあるとき。どれかにあれば出す形だと 125・100・47 で、役に立たない |
| 計画と公式サンプルの重なり | 0 | 1 | 1 | 6語の並びが3つ以上同じとき。1つ以上にすると 59・4・2 |
| 計画と `plan-examples.md` の重なり | 0 | 0 | 2 | 同じ。CCAR-P の2件は `4.6-004`（例1のもとになった問題）と `4.6-002` |
| `situation` の語数 | — | — | — | 上限（`stem_max`、なければ目安の上）の1.3倍。過去の計画は書き方が違うので、数は参考にならない |
| `avoid` に誤りごとの行 | — | — | — | `Wrong option (…)` の形を数える。新しい書き方の試しの計画6問（`plan-check-eval/fresh-plans/`）では0件 |

## 5. 確かめたこと

### 5-1. 過去の3試験の、変更の前と後

`stage5-1.md` の「3」と同じ比べ方（道具は `~/repos/claude-code-training.claude-tools/.cache/stage5-2/`。git の外）。

- **本物のデータ**：計画と問題の確認、集計、`--status`、`--blind`、`--realism`、`--sha`、確認用のページ、`author-status`、`./dev check`、`app/data/`。**違いは、テストの件数と時間だけ。**
- **わざと崩したデータ**：1試験で計画70問と問題60問を崩した写し（`check_ccar_f.py` のエラーが約90〜100件）。確認、`--status`、ページ、`validate.py` の出力は、すべて同じ。
- `./dev codex` の文は、過去の試験で1字も変わらないことをテストにした。
- 意図して変わる所：

  | どんなとき | 前 | 後 |
  |---|---|---|
  | 正解に書いた選択肢が問題にない | `KeyError` で落ちる | エラーとして知らせる |
  | 問題に `doc_gaps` がある、`data/doc-gaps/` にファイルがある | 「仕様にないフィールド」のエラー、または見ない | 「2-6」のとおりに確かめる |

- E2E は32件すべて成功。テストは208件 → 291件。うち10件は git を使う。開発用コンテナに git がなく飛ばされていたので、ユーザーの承認を得て `Dockerfile` に git を足した（2026-12-26）。**イメージを作り直していない環境では、`./dev image` を1回動かす**（git がなければ、10件は今までどおり飛ばされる）。

### 5-2. Codex の起動

使い捨ての worktree 2つに、CCAR-P 2612 の問題2問（1つ選ぶ、ドロップダウン）を写した仮の試験を作り、1回ずつ動かした。worktree とブランチは消した。

| 起動 | 結果 | 読み書きした場所（ログ） | トークン |
|---|---|---|---|
| 用紙だけ（①②③を同時に） | 3枚とも返事を保存できた | 道具の呼び出しは0回。空のフォルダには何も残らなかった | 約1.0万〜1.3万ずつ |
| 読むだけ | 突き合わせの返事を保存できた（1回目は、下の不具合で保存に失敗し、直したあとに同じ返事を読ませた） | 読んだのは、その worktree の手順書・計画・問題・まとめ資料・資料だけ。書き込みなし | 約5.8万 |
| 和訳 | スキルと手順書のとおりに、ブランチを作り、訳し、`./dev translate check` を使い、コミットした | 自分の worktree だけ | 約5.0万 |

- 和訳のときだけ、使い捨ての worktree を「信頼する」とする設定を、起動の引数で渡した。`~/.codex/` は変えていない。
- 読むだけの制限は、ほかの場所を**読む**ことまでは止めない。守らせているのは、スキルと依頼の文。

### 5-3. 一続きの流れ

- ②→③→⑤→⑥：用紙4枚 → Codex 3役と、サブエージェント `realism-checker`（返事は記録ファイルから取り出した） → `show` → `verdict` → `--status` まで、手で直さずにつながった。突き合わせ（④）も同じ画面に出た。
- ⑦→⑧→⑨→⑪：指示書 → 和訳 → `verify` → 取り込み → `check` → `diff` → 確認用のページまで、手で直さずにつながった。
- 実際に動かして見つけ、直した不具合：
  - 突き合わせの依頼の、返事の形の説明の行まで問題ID とみなしていた
  - ドロップダウンの外れ方が、どの行か分からない表示だった
  - 取り込んだあとに `verify` をもう一度動かすと、訳そのものを「自分の側の変更」と出していた
- ページはブラウザで開き、「注意」・補足・確認してほしい点が、正解を開くまで見えないことを確かめた。

### 5-4. 和訳の中身の確認の、当たり外れ

公開済みの540問に当てると、見つかった所は 51・35・22（CCAR-F・CCDV-F 2612・CCAR-P 2612）。いちばん多いのは「英文にない『だけ』『しか』」（29・22・11）で、直さなくてよいものも混ざる。**エラーではなく、読む所の候補として使う。**

### 5-5. 用語の補足

補足のある196問で、**文面の違いは0件**。次は違いではないが、記録する（問題も `terms.json` も直していない）。

- つなげ方だけが違う：`ccarp2612-og-2.1-003`（ADR と p95 の順番か空白）
- 一覧にない補足が9問：`ccdvf-bz-d2-039`、`d4-001`、`d4-005`、`d5-028`、`d5-029`、`d6-015`、`d6-020`、`d8-014`、`ccdvf2612-og-2.4-008`（問題ごとの補足）

## 6. 印の置き換え案（段階6で使う）

| ファイル、節 | 今の文 | 新しい文 |
|---|---|---|
| `docs/authoring/plan-loop.md` の「3」の1 | 用紙を作り、返事を記録する（段階5-2）。それまでは `docs/tasks/…/plan_sheet.py` で作る。 | `./dev review plan-sheets <試験ID> <スキル> --ids <ID>` で作る（対象の計画をコミットしてから）。返事は `./dev review save .cache/<試験ID>/plan-check/<スキル> <サブエージェントのID>` で保存し、`./dev review plan-show <試験ID> <スキル>` で指摘のある問題だけを読む。2回目は `--round 2` を付ける（フォルダは `<スキル>-r2`）。 |
| `review.md` の「2」のコマンド | `--blind` と `--realism` の2行 | `./dev review sheets <試験ID> <B> 1 --ids <ID>` の1行 |
| `review.md` の「2」の1 | エラーがないこと、`git status` で…確かめる | 1行目で、確認ツールにエラーがないことを確かめる。対象の問題にエラーか未コミットの変更があると、2行目は用紙を作らずに止まる。 |
| `review.md` の「2」の2・3 | ①②の用紙は…／③の用紙は…（段階5-2）。③と④で… | 2行目で、①〜④の用紙4枚と鍵ができる。**番号と選択肢の並びは、4枚とも同じ。** |
| `review.md` の「2」の表 | ①②の鍵 `key.json`、返事は `answers.json` の `full`・`options_only`。③④の鍵は `realism/key.json` | 鍵は、①〜④とも `key.json`。返事は、①`sheet-answers.json`、②`options-only-answers.json`、③`realism/design-answers.json`、④`realism/realism-answers.json`。④の2回目は `./dev review again <試験ID> <B> <回> --ids <ID>` で作る（`realism-2/`。鍵は別） |
| `review.md` の「2」の最後 | **①②の `Q1` と、③④の `Q1` は、別の問題**（…段階5-2でそろえる）。… | 消す |
| `review.md` の「3」の最初 | 返事はファイルに保存し…（段階5-2）。①②の採点は `--grade`、④の記録は `--realism-record`… | ①②③は `./dev codex-sheet`、⑤は `./dev codex-read` が保存する。④は `./dev review save <用紙> <サブエージェントのID>` で保存する。`./dev review show <試験ID> <B> <回>` が、`review/<B>.md` の表の形の1行ずつと、指摘のある問題の中身だけを出す（④は `review/realism.json` にも記録される。何度動かしてもよい）。 |
| `review.md` の「3」の表の② | `why` は、今の用紙では自由な文なので…（段階5-2で、役に選ばせる） | 当たった（ドロップダウンは全行）。理由は、役が `why` で選ぶ |
| `review.md` の「5」 | sha256 は `--sha <問題ID>` で出す（段階5-2で、自動で書く） | `./dev review verdict <試験ID> <B> <回> pass\|fix\|drop <ID>` で書く（sha256 と、見た「注意」の `doc_gaps` は自動。用紙のあとで変わった問題には書けない）。ユーザーに見せる問題には `--user pending` を付ける。コミットは自分でする |
| `review.md` の「5」の「注意」の項 | **`verdicts.json` の sha256 には「注意」の文が入らない**ので、… | 合格のあとで「注意」の英文を直すと、`author-status` の「再レビュー」に出る。⑤で確かめ直し、判定を書き直す。 |
| `review.md` の「8」の「見せる」の1 | …から作る（段階5-2）。 | …から `./dev author-page <試験ID>` で作る（`user` が `pending` の問題が出る。選ぶときは `--ids`）。 |
| `batches.md` の「4」の `realism-checker` の行 | 書き写さず、記録のファイルから取り出して保存する（段階5-2） | 書き写さず、`./dev review save <用紙> <サブエージェントのID>` で保存する |
| `batches.md` の「6」の表 | …空のフォルダで動かす**（段階5-2） | `./dev codex-sheet <用紙>…`（用紙の中身だけを渡し、リポジトリの外の空のフォルダで動く。①②③を並べると同時に動く） |
| 同 | …読むだけで見せる**（段階5-2）。スキル `author-crosscheck` を名指しする | `./dev codex-read <依頼>`（Claude の worktree を、読むだけで見せる。スキル `author-crosscheck` を名指しする） |
| 同 | スキル `author-translate` の名指しは段階5-2 | スキル `author-translate` を名指しする。指示書がコミットされていないと起動しない |
| `translation.md` の「2」の1 | （足す） | 候補は `./dev author-terms apply <試験ID> --terms <用語,…>` で並べ、`--write` で写す（複数形や別の書き方は探さない） |
| `translation.md` の「3」 | 取り込む前に確かめる（段階5-2）。 | `./dev translate verify <指示書>` で、取り込む前に確かめる。終了コードが0以外なら取り込まない。自分の側の変更は、知らせるだけ。 |
| `translation.md` の「4」の1 | 機械で確かめる（段階5-2）：… | `./dev translate check <指示書>` で確かめる：…。出てくるのは、読む所の候補（全部が誤りではない）。 |
| `translation.md` の「4」の6 | （変わった欄だけを出して読む） | （`./dev translate diff <前のコミット> <後のコミット> <直しの指示書>` で、変わった欄だけを読む） |
| `translation.md` の「7」の5 | …累計で**確かめる。 | …累計で** `./dev translate check <指示書>` を動かして確かめる（長さは、バッククォートを除いた文字数）。 |
| `translation.md` の「8」の2 | `ja` から作り（段階5-2） | `./dev author-page <試験ID> --translation --ids <ID>` で作り（「注意」は全件が出る） |
| `translation.md` の「8」の5 | 見せた訳と今の訳が同じことを確かめてから | 見せた訳と今の訳が同じことを、ページにあるコミットとの `./dev translate diff` で確かめてから |
| `plan.md` の「6」の6 | （検証ツールの対応は、段階5-2で行う。…報告する。） | かっこの文を消す |
| `docs/authoring/README.md` の状態の行 | 手順書の「（段階5-2）」の印は、まだツールがない所（…） | 消す |
| `docs/data-format.md` の「2-6」の最後（共通の取り決め） | `tools/validate.py`・`tools/build.py`・アプリは、まだこの欄に対応していません（…）。**対応するまでは、書くと検証でエラーになります。** | `tools/validate.py` が形とファイルの有無を、`tools/check_ccar_f.py` が計画の `gaps`・資料の台帳との一致を確かめます。アプリの画面には、まだ出ません（`docs/tasks/claude-005-authoring-process/roadmap.md` の段階7-3）。 |
| `schema/doc-gap.schema.json` の `description` | （段階5-2で足す） | 消す |
| `docs/authoring/setup.md` の「6」 | （足す） | 直す用語を使っている問題は `./dev author-terms check` で照らす |
| `AGENTS.md` の「5」のコマンドの一覧（共通の取り決め） | （足す） | `./dev review`・`./dev translate`・`./dev codex-sheet`・`./dev codex-read`・`./dev author-page`・`./dev author-terms` を1行ずつ（引数は `./dev help`） |

「2-6」、`schema/`、`AGENTS.md` は、直す前にユーザーの承認が要る。

## 7. 申し送り

### 段階6

- 「6」の置き換え。そのあと `./dev check`（スキルが指す節の確認も動く）。
- `plan_sheet.py` は、置き換えたら使わない。
- `question-writer` の定義は直さなくてよい（コマンドは `./dev check` と `check_ccar_f.py` だけで、どちらも同じ形）。
- 通し読みでは、`./dev review -h` と `./dev help` だけで引数が分かるかも見る。

- `Dockerfile` に git を足したので、`main` に入れたあと、ほかの PC などで使うときは `./dev image` で作り直す。この PC のイメージは作り直した（全部の worktree で共通）。

### 段階7-1

- 和訳の Codex は `~/repos/claude-code-training.codex` で動かす（ユーザーの設定で「信頼する」になっているフォルダ）。ほかのフォルダで動かすなら、設定がないと書き込めないおそれがある。
- 突き合わせは2問で約5.8万トークンかかった。バッチ（4〜7問）での量を測る。
- 役に渡す `realism-checker` の軽い注意（`ok: true` の `note`）は、2問で5件あった。`show` は全部出すので、多すぎるなら絞る。
- 選択肢の長さの測り方を変えたので、過去の記録（`docs/ccar-p-2612/review/translation.md`）の数字とは少し違う。今の測り方では、比の差が +8.5%・+0.5%・+2.8%、正解がいちばん長い割合の増えが +18・−2・+9 ポイント（CCAR-F・CCDV-F 2612・CCAR-P 2612）。
- 確認用のページの印と指摘は、ページの中身が変わると消える。ユーザーが書いている途中で作り直さない。

### ついでに分かったこと（直していない）

- 公開済みの `ccarp2612-og-3.1-005` の行 `e`（読む・検索・コメントの道具だけを、あらかじめ許可する。正解は No）に、解く役が Yes と答え、設計の筋と現場の確認役も「No とは言い切れない」とした。試しに使った問題で、3役とも1回ずつの答え。直すかはユーザーが決める。
