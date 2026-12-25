# 段階4-2：手順書とひな形、レビュー・量産の回し方・和訳（記録）

- 状態：完了（2026-12-25、Claude Code。同日、ユーザーがレビューして了承）
- ブランチ：`app/authoring-docs`（`~/repos/claude-code-training.claude-docs`）。push とマージはしていない

## 1. 作ったもの

| もの | 場所 |
|---|---|
| 工程5〜7の手順書 | `docs/authoring/` の `review.md`、`batches.md`、`translation.md` |
| サブエージェントの定義 | `.claude/agents/` の `realism-checker.md`（現場の確認役。Read だけ）、`translation-checker.md`（和訳の確認役）。`question-writer.md` に「直しを頼まれたとき」 |
| スキル5つ | 本体は `docs/authoring/skills/`。Claude Code は `author-batches`・`author-review`・`author-translation-check`、Codex は `author-translate`・`author-crosscheck` |
| ひな形 | `templates/codex/`（和訳、和訳の直し、突き合わせ）、`templates/review/`（`realism.md`・`design.md`・`batch.md`）、`templates/briefs/`（`realism.md`・`question-fix.md`・`translation-check.md`）、`templates/exam/review/`（`style-check.md`・`supplements.md`・`translation-notes.md`・`translation.md`） |
| 流れ | `README-full.md` の「1-1 いまの続き」と工程5〜7。`docs/authoring/README.md` の「2」〜「6」と「6-1 役ごとの入口」 |
| `AGENTS.md` | 23,665 → 18,359バイト、239 → 172行（`agents-slim.md`）。移した先は `docs/dev-environment.md`、`docs/question-sources.md` |

## 2. 決めたこと

**ユーザー（2026-12-25）**：`AGENTS.md` を `agents-slim.md` の案のとおり小さくする。`./dev new-exam` を足し、「IDの略号」を「出典の略号」に直す。

**Claude**：

| こと | 理由 |
|---|---|
| 直しは、**新しく起動した** `question-writer` に、バッチ分をまとめて頼む | レビューの間に5分を超えて、書いた本人のキャッシュが切れる。長い会話の読み直しより、起動（約0.8万）と読み込みのほうが少ない見込み（見積もり。実測は7-1） |
| 量産のセッションは、**バッチ3つまで**か、分野の終わりまで | 会話が伸びるほど、1回のやりとりの読み直しが増える。2つでも3つでも1バッチあたりの差は小さい見込みなので、ユーザーの手間の少ないほうにした（見積もり。実測は7-1） |
| 引き継ぎは、試験フォルダの `README.md` の「1-1」に書き換えで書く | `log.md` に足していくと、次のセッションが読む量が増える |
| 和訳は10〜20問で1つの指示書にし、セッションの始めに出す | バッチごとに出すと、Codex の起動と決まりの読み込みが重なる |
| 補足（`supplement`）は、和訳に渡す前に Claude が入れる | Codex が書いてよいのは `ja` だけ（`AGENTS.md` の「3-1」） |
| 作風の確認の記録は、試験に1つの `review/style-check.md` | 前の決定を1か所で探せるようにする |
| 試作の記録のひな形（`review/pilot.md`）は作らず、`review/batch.md` を使う | 中身が同じ |
| 和訳の確認役にも定義を作った（依頼は、ひな形だけでよいとされていた） | 決まった部分の置き場所が要り、汎用の起動（約3.5万）を毎回払わずに済む |
| 突き合わせの依頼は `.cache/` に置き、コミットしない | Codex は答えを返すだけで、状態も作業メモも書かないため |

## 3. 確かめたこと

| こと | 結果 |
|---|---|
| スキルをリンクから開く（Claude Code） | 開けた。セッションの途中で一覧に3つが現れ、`author-review` の本文が読み込まれた |
| スキルをリンクから開く（Codex 0.162.1） | 開けた。2つとも、指す先の手順書の節まで読んだ（`codex exec -s read-only`、約1.2万トークン）。スキルの名前は、頼む文で名指しした |
| `realism-checker` の返事 | 形は注文どおり。4問で、欠陥のある3問をすべて不合格、指摘のない1問は合格 |
| 同じ文面を汎用で動かしたもの | 8問で、欠陥のある7問のうち5問を不合格、指摘のない1問は合格。外した2問のうち 1.3-002 は、設計の筋の役が見つけた |
| **起動の量** | `realism-checker` の最初のターンは **3,998トークン**（書き込み。4問の用紙を読んだあとの合計は約1.7万）。汎用は35,514 |
| 設計の筋の用紙（`review/design.md`。Codex、用紙だけ） | 8問で、筋の欠陥が分かっている3問（1.1-001、1.3-002、3.5-004）をすべて指摘。3.4-923 の別の弱さも見つけた。指摘のない1問にも `numbers` の指摘（問題文に量が書かれていない、という細かいもの）が1つ。約1.2万トークン |
| 通し読み（この会話を知らないサブエージェント） | 迷った所27、食い違い7。ツールの話を除いて直した。**直したあとの版を、別のサブエージェントでもう一度は読ませていない**（段階6の2で読ませる） |
| 作成コマンド | 新しいひな形で `--flow full` が作れた（使い捨ての写し）。`./dev check` は通る |

- 試しは1回ずつ、数問ずつ。分かるのは大きな差だけ。

## 4. 段階5-2 への注文

手順書の「（段階5-2）」の印ごとに、することと、読み書きするもの。コマンドの名前は、5-2 で決めてよい。

| # | すること | 使う所 | 渡すもの | 返すもの・書くもの | 合わせる形 |
|---|---|---|---|---|---|
| 1 | 計画の確認の用紙を作り、返事を記録する | `plan-loop.md` の「3」 | 問題ID。返事の JSON | 用紙3枚と鍵。指摘のある問題だけの一覧、選択肢だけの当否と理由の内訳 | `templates/review/plan-check.md`。今の代わりは `scripts/plan_sheet.py`（ドロップダウンに未対応） |
| 2 | 英文の用紙を一度に作る | `review.md` の「2」 | 試験ID、バッチ、回、問題ID | `.cache/<試験ID>/review/<B>/r<回>/` に、①`sheet.md` ②`options-only.md` ③`realism/design.md` ④`realism/realism.md` と鍵。**①〜④で、番号と選択肢の並びをそろえ、鍵を1つにする**。未コミットの変更があればエラー | ③④の文面は `templates/review/design.md`・`realism.md` から読む（ツールの中に写さない）。②は `why` を `principle`・`shape`・`guess` から選ばせる。過去の3試験（`plan_format` 1）の出力は変えない |
| 3 | 用紙だけを渡して、リポジトリの外の空のフォルダで Codex を動かす | `batches.md` の「6」 | 用紙のファイル、返事の保存先 | 返事の JSON、終了コード。記録は `.cache/<試験ID>/codex/` | 今回は `codex exec --skip-git-repo-check -s read-only -C <空のフォルダ> -o <返事> - < <用紙>` で動いた。用紙のパスや問題ID を、文面に出さない |
| 4 | Claude の worktree を、読むだけで Codex に見せる | `batches.md` の「6」 | 突き合わせの依頼（`crosscheck-<試験ID>-<B>.md`） | 返事の JSON | スキル `author-crosscheck` を名指しする。`-s read-only -C <Claude の worktree>` |
| 5 | 返事を受けて、指摘のある問題だけを出す | `review.md` の「3」、`batches.md` の「4」 | `answers.json`、`realism/design-answers.json`、`realism/realism-answers.json`、`crosscheck-answers.json` | 画面には、問題ごとに1行と、`ok: false`・④の軽い注意・`plan`／`contradicted`／`not_found` だけ。④は今までどおり `realism.json` にも書く | ④の返事は会話に入るので、書き写さずに、サブエージェントの記録ファイルから取り出せるとよい |
| 6 | 判定を書く | `review.md` の「5」 | 問題ID、`pass`・`fix`・`drop`、回、バッチ、`user` | `verdicts.json`（sha256 を自動で入れる） | 今の形のまま。「注意」の文は sha256 に入らないので、使う「注意」の英文の sha も持てるとよい（欄を足すかは5-2で決める） |
| 7 | 指示書で Codex を動かす（`./dev codex` を直す） | `batches.md` の「6」、`translation.md` の「2」 | 和訳か、和訳の直しの指示書 | 終了コード、最後の返事 | 依頼の文を「スキル `author-translate` を使って、指示書 … を実行する」に替える（今は、新しい試験にない `docs/<試験ID>/batches.md` を指す）。過去の3試験は今の文のまま |
| 8 | 和訳を取り込む前に確かめる | `translation.md` の「3」 | 指示書 | Codex の側：許す変更（一覧のファイルの `ja`、指示書の「状態」「作業メモ」、`docs/glossary.md`、取り込んだ `app/*` の分）のほかがあれば、ファイルと欄を出してエラー。自分の側：一覧のファイルが変わっていれば、問題ID と欄を出す | 指示書の `- 試験ID：`、`- ブランチ：`、`- 取り込むブランチ：`、`- 渡したときのコミット：`（どれもバッククォートで1つ）と、`## 渡すファイル` の下の ` ```text ` の1行1パス |
| 9 | 和訳の中身を確かめる | `translation.md` の「4」の1、「7」の5 | 指示書か、問題ID | 問題ID・欄・種類の一覧。選択肢の比と、正解がいちばん長い割合（日本語／英語。指示書の累計） | もとは `~/repos/claude-code-training.claude/.cache/ccar-p-2612/review/ja1/mech.py`（git の外）。Codex も訳しながら使う |
| 10 | 確認用のページを、問題の `ja` から作る | `review.md` の「8」、`translation.md` の「8」 | 問題ID（省けば `user` が `pending` のもの）。関門④は、選んだ問題ID と「注意」 | HTML 1つ | `review/<B>.md` の `## <問題ID>` の節（「確認してほしい点」）を、**正解を開くまで見えない所に**添える。「注意」と補足も出す。「仮の訳です」の文は消す |
| 11 | 変わった欄だけを出す | `translation.md` の「4」の6 | 2つのコミットと、指示書 | 問題ID・欄ごとの、英文・前の訳・今の訳 | 8 と同じ部品で作れる |

- **一覧（`roadmap.md` の「段階5」）にない、足すもの**：2 の番号をそろえること、5、11。
- **手順に合わせて直すもの**：`--status` の「次にやること」（`plan_format` 2 では「Claude 英文」「Claude 直し」、和訳に出していない合格の問題の数、`fix` にした控えの分）。`doc_gaps` の検証とビルド。スキルのリンク切れと入口の大きさ（目安は1つ2KBまで。今の最大は約1.1KB）。
- **いらなくなるツールはない。** 関門③のくじは、`python3 -c` で足りる。
- `translation.md` の「2」の1（補足を入れる）は、`terms.json` を検索して写す作業。ツールにすれば、`terms.json` との一致の確認（`stage4-1.md` の「4」）と一緒にできる。必須ではない。

## 5. 申し送り

### 段階6

- 手順書の「（段階5-2）」の印を、実際のコマンドに置き換える。
- **通し読みを、もう一度新しいサブエージェントで行う**（直したあとの `review.md`・`batches.md`・`translation.md`）。
- 新しく作った定義は、セッションの途中ではすぐに見えないことがある（今回は、作ってから数分後に見えた。統合用のフォルダで始めて、この worktree を足したセッション）。
- `.claude/`・`.agents/` への書き込みは、auto mode が2回止めた（`AGENTS.md` などと一緒の書き込みも1回）。理由は出ない。ユーザーに、ファイル名を挙げて承認してもらえば通った。5-2・6 で定義やスキルを直すときも、先に承認をもらうとよい。
- `claude -p`（コマンドの認証）は、2026-12-25 も切れている。

### 段階7-1

- **本体の会話の量を、セッションごとに測る**（バッチ3つまで、がよいか）。直しを新しく起動する決定も、消費で見る。
- 量産の前に `review/translation-notes.md` の「1」（試験の特徴）を書く。
- 最初の和訳の指示書に、訳語の一覧を付ける（`approval-3-2.md` の「5」の表。中身は `translation-guide-candidates.md` の「3」）。1回だけなので、ひな形には中身を入れず、場所だけを書いた。
- 設計の筋の役の `numbers` に、細かい指摘が多すぎないかを見る。
- 解く役を Claude と Codex の両方で行うこと、CCAR-P 2612 との比べ方は、共通の手順書に書いていない（`flow-redesign.md` の「9」）。`docs/ccdv-p/README.md` の「2」に書く。

### 段階7-2

- `README-partial.md` を、`README-full.md` の「1-1」と工程5〜7にそろえる（スキルの名前だけを書く形）。
