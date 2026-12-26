# Claude Certified Developer – Professional（`ccdv-p`）：作問の流れと進み具合【全更新】

- 状態：作業中
- 進め方：**全更新**（新しい試験、または改訂で問題をすべて作り直す）
- 作業中はこのファイルを見る。ここには、工程ごとの担当・読むもの・書くもの・終わりの条件だけを書く。やり方は `docs/authoring/` の手順書にある
- `docs/authoring/` で始まらないパスは、ことわりがなければこのフォルダ（`docs/ccdv-p/`）からの相対

## 1. 進み具合

工程2〜4は、試作のぶんが終わったら「試作まで完了」と書き、全分野が終わったら「完了」にする。いまの分野とスキルは「メモ」に書く。

| # | 工程 | 状態 | ブランチ | 終わった日 | メモ |
|---|---|---|---|---|---|
| 0 | 取り決め（関門①） | 完了 | `app/ccdv-p-setup` | 2026-12-26 | `approval.md` |
| 1 | 資料 | 完了 | `app/ccdv-p-batches` | 2026-12-26 | 201件（ガイド3件を含む）。「ガイドだけ」のスキルはない。言葉の単位の「ガイドだけ」は `sources.md` に表 |
| 2 | まとめ資料 | 試作まで完了 | `app/ccdv-p-batches` | 2026-12-26 | D2（2.1〜2.4） |
| 3 | 差の確認 | 試作まで完了 | `app/ccdv-p-batches` | 2026-12-26 | D2。CHANGED は G-2.1-a の1件だけ。相談の要る差はない |
| 4 | 計画と英文 | 試作まで完了 | `app/ccdv-p-batches` | 2026-12-26 | D2 の試作7問（2.1、2.2、2.4） |
| 5 | 試作（関門②） | 作業中 | `app/ccdv-p-batches` | | 1回目は通らず、作問方針を見直した。7問を作り直し、和訳まで終えた。関門②の2回目の答え待ち |
| 6 | 量産（関門③） | 未着手 | | | |
| 7 | 和訳（関門④） | 未着手 | | | |
| 8 | 公開 | 未着手 | | | |
| 9 | 振り返り | 未着手 | | | |

### 1-1. いまの続き

セッションを区切るたびに、**書き足さずに書き換える**（10行まで。書くものは `docs/authoring/batches.md` の「3」）。問題の数は書かない（`./dev author-status ccdv-p` で見る）。

- 次にすること：関門②の2回目の答えを受けて反映する（`docs/authoring/review.md` の「8」の「記録する」から。答えは `review/style-check.md` の「2回目」に書く）。通ったら、試作の分野（D2）の残りの29問の割り当てから工程6に進む。**それまで工程6に進まない**
- ユーザーの答え待ち：作風の確認（7問。ページは `~/repos/claude-code-training.claude/.cache/ccdv-p/user-check/style.html`。なければ `./dev author-page ccdv-p`）と、次の4つ
  1. 選択肢だけで正解が当たることを気にするか（最後の形で7問中5問。理由は5問とも「原則どおりだから」。公式サンプルは12問中12問）
  2. ドロップダウンの問題を入れるか（今は入れない）
  3. 正解を隠して解く役を、量産では Codex だけにするか（2回の試作とも、Claude と Codex の正誤は同じ）
  4. まとめ資料の消費を減らす3つの案（`log.md` の「まとめ資料の消費を、量産で減らす案」）
- 分野のまとめ資料をこれから書くとき：Question angles は、2.1〜2.4 と同じ列（用語、理解、状況、答え、取り違えやすい技術）にする。ひな形の列は使わない
- ほかの試験と共通の手順書への広げ方は保留（`docs/tasks/claude-007-question-style-other-exams.md`）。この試験では扱わない
- 動いているもの：なし。和訳に渡していて、直してはいけないファイル：なし

## 2. 決めたことと、関門の記録

| 日付 | 工程・関門 | 決めたこと |
|---|---|---|
| 2026-12-26 | 工程0 | 試験ガイドは Version 1.0（2026年11月）を正にする（ユーザーが資格ページから PDF と URL を渡した） |
| 2026-12-26 | 工程0 | ガイドにない形式（ドロップダウンなど）が本番に出るかは、まだ分からない（ユーザー） |
| 2026-12-20 | この試験だけの確かめ方 | 試作と量産の結果を CCAR-P 2612 の数字と比べる。解く役は、試作だけ Claude と Codex の両方で行う。Claude の利用量を、本体の会話とサブエージェントに分けて測る。数字と読み方は `docs/tasks/claude-005-authoring-process/flow-redesign.md` の「9」、測るものの一覧は `docs/tasks/claude-005-authoring-process/roadmap.md` の「2」の「7-1」 |
| 2026-12-26 | 関門① | 取り決めを承認（8つとも推奨どおり。`approval.md`）。知識の細かさは名前や値で決めない、複数選ぶ問題は15問、試作は D2 から7問（2.1 を3問、2.2 と 2.4 を2問ずつ。1問は複数選ぶ問題）、補足は14語（`terms.json`）、OWASP と NIST は資料に足さない、ドロップダウンは入れずに関門②で見直す |
| 2026-12-26 | 工程0 | 用語の選択を試験ごとの `terms.json` に分け、スキルの一覧を `exam.md` から `plan/targets.json` に移した（共通の手順も直した） |
| 2026-12-26 | 利用量の実測（ユーザー） | CCDV-P が完成するまでのトークンを実測して残す。**セッションの始めに** `python3 -I docs/ccdv-p/usage/measure.py --add "<作業>"` を Linux 側で動かす（いまのセッションを登録し、前のセッションの分も数え直す）。結果の `usage/usage.json` と `usage/usage.md` は、そのセッションの最初のコミットに入れる。もとの記録は約1か月で消えるので、間を空けない |
| 2026-12-26 | 関門②（1回目） | **通っていない。** 「全体的に CCDV でなく CCAR の問題になっている」（ユーザー）。作問方針を見直し、用語から作る、決め手は技術のふるまい、計算で決めない、60〜90語、に変えた（`exam.md`、理由は `review/style-redesign.md`、答えは `review/style-check.md`）。試作の7問は作り直す |
| 2026-12-26 | 関門②（1回目） | CCDV-P 以外の試験と、共通の手順書・ひな形をどうするかは保留（`docs/tasks/claude-007-question-style-other-exams.md`） |

作業中に気づいたことは `log.md` に書く。

## 3. 流れ

```
工程0 取り決め ─(関門① 承認。main にマージ)→ 1 資料
  → 試作の分野：2 まとめ資料（全スキル） → 3 差の確認 → 4・5 試作の6〜8問だけ、計画、英文、レビュー → 試作の和訳
      ─(関門② 作風)→ exam.md・checks.md に反映
  → 6 量産：試作の分野の残りの問題 → ほかの分野を1つずつ [2 → 3 → スキルごとに回す] ─(関門③ 抜き取り。作業は止めない)
  → 7 和訳（合格したバッチから） → Claude のクロスレビュー（checked） ─(関門④ 和訳)
  → 8 公開（ユーザーが main にマージ）
  → 9 振り返り（共通の手順・checks.md・ひな形に上げるものを反映）

スキルごとに回す：計画 → 現場の確認役（計画） → 英文 → レビュー → 直し
```

- **計画と英文は、1スキル（1バッチ）ごとに回す。** 分野の計画がそろうのを待たない。まとめ資料と差の確認は、分野のぶんを先に終える（となりのスキルとの境目を決めるため）。
- まとめ資料と、計画・英文は、別のサブエージェントに頼む。計画を書いたサブエージェントが、続けて英文を書く。
- 量産と和訳は、分野ごとに並行してもよい。必須ではなく、トークンに余裕があるときに使う手段（`docs/authoring/batches.md`）。
- **旧版の `exam.md`、ロードマップ、台帳、まとめ資料、計画、問題は、どの工程でも読まない。** 旧版で見るのは、進め方を決めるときの試験ガイドと、工程0の引き継ぐ表（`inherit.md`。過去の3試験は `docs/authoring/setup.md` の「5」にある場所）だけ。ほかの試験の台帳とまとめ資料は、資料を探す手がかりとしてだけ見てよい。

## 4. 工程ごとの中身

### 工程0 取り決め

- 担当：Claude が案を作り、ユーザーが承認する（関門①。承認まで工程1に進まない）
- ブランチ：`app/ccdv-p-setup`
- 読むもの：`docs/authoring/setup.md`（最新の試験ガイドのたどり方も、ここにある）
- 書くもの：`exam.md`、`exam.json`、`terms.json`、`plan/targets.json`、`inherit.md`、`approval.md`、`sources.md`（この試験と近い試験のガイドだけ）、`data/exams/ccdv-p.json`、`data/editions.json`、`docs/authoring/terms.json`、`AGENTS.md` の「3」の表の1行、このファイルの「2」
- 終わりの条件：
  - 引き継ぐ表の「使う」とした行を、すべて移す先に書いた。用語の補足の全件を確かめた
  - ユーザーが承認し、「2」に記録した。`./dev check` が通る
  - ユーザーが `main` にマージし、`main` から `app/ccdv-p-batches` を作った

### 工程1 資料

- 担当：Claude
- ブランチ：ここから工程7まで `app/ccdv-p-batches`（公開まで `main` にマージしない）
- 読むもの：`docs/authoring/sources.md`、`exam.md` の「1」、`plan/targets.json` の `task_statements`
- 書くもの：`sources.md`（台帳）、`.cache/ccdv-p/sources/`（取得した資料、`chunks/`、`index/`。git の外）
- 終わりの条件：台帳の資料をすべて取得し、スキルごとに資料があるか（ないスキルは「ガイドだけ」）を台帳に書いた

### 工程2 まとめ資料

- 担当：Claude。`notes/00-exam.md` は指揮役、スキルごとの資料はサブエージェント `notes-writer`（1スキルに1つ）
- 読むもの：指揮役は `docs/authoring/notes.md`。サブエージェントの読むものは、その定義にある
- 書くもの：`notes/00-exam.md`（最初の分野のときだけ）、`notes/ts/<スキル>.md`
- 終わりの条件：その分野のすべてのスキルのまとめ資料がある

### 工程3 差の確認

- 担当：Claude（指揮役）。**ユーザーの確認はない**（決まりで決まらない差が出たときだけ相談する）
- 読むもの：`docs/authoring/notes.md` の「2」「6」、`docs/authoring/authoring-guide.md` の「3」
- 書くもの：`notes/ts/<スキル>.md` の差の節（CHANGED の行だけ）を確かめ直し、何問にもまたがる条件を Question angles の節に書く。初出の書き方か出さない語が決まったら `exam.json`
- 終わりの条件：その分野の CHANGED の行をすべて確かめた。相談の要る差がない（あれば相談して「2」に記録した）

### 工程4 計画と英文

- 担当：Claude。割り当てと確認役への受け渡しは指揮役、計画と英文はサブエージェント `question-writer`（1スキルに1つ）、計画の確認は現場の確認役（別の新しいサブエージェント）
- 読むもの：指揮役は `docs/authoring/plan-loop.md`、`exam.md`、`plan/targets.json`、その分野のまとめ資料の Question angles。サブエージェントの読むものは、その定義にある
- 書くもの：`plan/allocation.md`、`plan/d<N>/<問題ID>.json`、`data/questions/ccdv-p/`（`ja` 以外）、「注意」の英文（`data/doc-gaps/ccdv-p/`。差の区分が `guide` の問題があれば）、`log.md` の「計画の確認」
- 終わりの条件（1スキルごと）：割り当てた問題の計画が確認役を通り、英文がコミットされ、確認ツールにエラーがない。続けて、同じスキルのレビューに進む（試作では、試作の全スキルの英文がそろってから、まとめて `pilot` のレビューに進む）

### 工程5 試作

- 担当：Claude が指揮し、サブエージェントと Codex に頼む（役の表は `docs/authoring/review.md` の「1」）。ユーザーが作風を確かめる（**関門②。反映するまで工程6に進まない**）
- 進め方：スキル `author-batches`（試験ID を渡す）。試作の分野で、試作の問題だけを1つのバッチ `pilot` にする
- 順番：工程4 → レビューと直し → 全問が合格 → 和訳と確認（工程7と同じ手順）→ 確認用のページ → 関門② → 反映
- 書くもの：問題とその和訳、`review/pilot.md`、`review/verdicts.json`、`review/realism.json`、`review/translation-notes.md`、`review/translation.md`、`review/style-check.md`、`review/supplements.md`（一覧にない補足が要るときだけ）。反映は `exam.md`、`exam.json`、`plan/targets.json` と、`docs/authoring/checks.md`（別のブランチで直す。`docs/authoring/batches.md` の「7」）
- 終わりの条件：試作の全問が合格し、和訳が `checked` になり、ユーザーが作風を確かめた。指摘を反映し、直した問題をユーザーがもう一度見た。`exam.md` の語数を確定した

### 工程6 量産

- 担当：工程5と同じ。ユーザーは、抜き取りで作風を確かめる（**関門③。作業は止めない**）
- 進め方：スキル `author-batches`（試験ID を渡す）。1つのセッションでバッチ3つまで
- 順番：試作の分野の残りの問題（まとめ資料はできている。割り当て表に行を足して工程4から）→ ほかの分野を、配分の大きい順に1つずつ（工程2・3 → 割り当て → スキルごとに回す → 配分の確認 → 関門③）
- 書くもの：分野ごとの工程2〜4の成果物、`review/<バッチ>.md`、`review/verdicts.json`、`review/realism.json`、`review/style-check.md`、`review/supplements.md`（一覧にない補足が要るときだけ）
- 終わりの条件：`plan/targets.json` の問題数だけ合格した（`./dev author-status ccdv-p`）。関門③の指摘をすべて直した

### 工程7 和訳

- 担当：Codex が和訳と直し、Claude が全問を確かめて `checked` を付け、ユーザーが和訳を確かめる（**関門④。確かめるまで公開しない**）
- 進め方：Claude はスキル `author-translation-check`、Codex はスキル `author-translate`
- 始める時期：試作のぶんは工程5で行う。量産のぶんは、合格したバッチから工程6と並行する（関門③で見せる問題は、見せる前に `checked` まで終える）
- 書くもの：和訳の指示書と直しの指示書（`docs/tasks/`）、補足（`supplement`。Claude）、`ja`（Codex）、`ja.status` の `checked`（Claude）、`review/translation-notes.md`、`review/translation.md`
- 終わりの条件：すべての問題と「注意」の `ja.status` が `checked` 以上で、ユーザーが和訳を確かめ、指摘を直した。渡している指示書が残っていない

### 工程8 公開

- 担当：Claude がチェックリストを確かめて変える箇所を用意し、ユーザーが `main` にマージする
- **始める条件**：`docs/authoring/release.md` の本文が書けている（「目次だけ」なら、先に書く）。「注意」のある試験では、アプリの画面に「注意」が出る
- 読むもの：`docs/authoring/release.md`
- 書くもの：マージの順番の案、`NOTICE.md`・リポジトリ直下の `README.md` のライセンス表示、`AGENTS.md` の試験の一覧の状態、`data/editions.json`。改訂なら、旧版の `edition.until` が工程0で入れたとおりかを確かめる
- 終わりの条件：ユーザーが `main` にマージし、GitHub Pages に出た

### 工程9 振り返り

- 担当：Claude が案を作り、共通の取り決めを変えるときはユーザーが承認する
- 読むもの：`docs/authoring/release.md` の振り返りの節、`log.md`、`exam.md`、`review/`、このファイル
- 書くもの：`inherit.md` の「1」の残りの列と「2」、`docs/authoring/` の手順書、`checks.md`、`templates/`（このひな形と、`exam.md` の項目の候補を含む）への反映
- 終わりの条件：`inherit.md` を埋めた。上げるものを反映した（または、ないと「2」に記録した）。「1」の工程をすべて「完了」にした
