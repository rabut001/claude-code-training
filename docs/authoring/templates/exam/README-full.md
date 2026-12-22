# <試験名>（`<試験ID>`）：作問の流れと進み具合【全更新】

- 状態：作業中
- 進め方：**全更新**（新しい試験、または改訂で問題をすべて作り直す）
- 作業中はこのファイルを見る。ここには、工程ごとの担当・読むもの・書くもの・終わりの条件だけを書く。やり方は `docs/authoring/` の手順書にある
- `docs/authoring/` で始まらないパスは、ことわりがなければこのフォルダ（`docs/<試験ID>/`）からの相対

## 1. 進み具合

| # | 工程 | 状態 | ブランチ | 終わった日 | メモ |
|---|---|---|---|---|---|
| 0 | 取り決め（関門①） | 未着手 | | | |
| 1 | 資料 | 未着手 | | | |
| 2 | まとめ資料 | 未着手 | | | |
| 3 | 差の確認 | 未着手 | | | |
| 4 | 計画 | 未着手 | | | |
| 5 | 試作（関門②） | 未着手 | | | |
| 6 | 量産（関門③） | 未着手 | | | |
| 7 | 和訳（関門④） | 未着手 | | | |
| 8 | 公開 | 未着手 | | | |
| 9 | 振り返り | 未着手 | | | |

## 2. 決めたことと、関門の記録

| 日付 | 工程・関門 | 決めたこと |
|---|---|---|
| | | |

作業中に気づいたことは `log.md` に書く。

## 3. 流れ

```
工程0 取り決め ─(関門① 承認)→ 1 資料 → 2 まとめ資料 → 3 差の確認 → 4 計画（試作の分野だけ）
  → 5 試作 → レビュー → 試作の和訳 ─(関門② 作風)→ exam.md・checks.md に反映
  → 6 量産：分野ごとに [2 → 3 → 4 → バッチ（作問・レビュー・直し）] ─(関門③ 抜き取り。作業は止めない)
  → 7 和訳（合格したバッチから） → Claude のクロスレビュー（checked） ─(関門④ 和訳)
  → 8 公開（ユーザーが main にマージ）
  → 9 振り返り（共通の手順・checks.md・ひな形に上げるものを反映）
```

- 工程2〜4は、**最初に試作の分野だけ**行う。残りの分野は、工程6の中で**分野ごとに** 2 → 3 → 4 → バッチ と回す。
- 1つのサブエージェントが、1スキルのまとめ資料と計画を続けて書いてよい。
- 量産と和訳は、分野ごとに並行してもよい。必須ではなく、トークンに余裕があるときに使う手段（`docs/authoring/batches.md`）。
- **旧版の `exam.md`、ロードマップ、台帳、まとめ資料、計画、問題は、どの工程でも読まない。** 旧版で見るのは、進め方を決めるときの試験ガイドだけ。

## 4. 工程ごとの中身

### 工程0 取り決め

- 担当：Claude が案を作り、ユーザーが承認する（関門①。承認まで工程1に進まない）
- 読むもの：`docs/authoring/setup.md`、公式の資格ページからたどった最新の試験ガイド、`AGENTS.md` の試験の一覧
- 書くもの：`exam.md`、`exam.json`、`targets.json`、`data/exams/<試験ID>.json`、このファイルの「2」。`AGENTS.md` の試験の一覧に1行足す
- 終わりの条件：ユーザーが承認し、「2」に記録した。`./dev check` が通る

### 工程1 資料

- 担当：Claude
- 読むもの：`docs/authoring/sources.md`、`exam.md` の資料の範囲
- 書くもの：`sources.md`（台帳）、`.cache/<試験ID>/sources/`（取得した資料、`chunks/`、`index/`。git の外）
- 終わりの条件：台帳の資料をすべて取得し、スキルごとに資料があるか（ないスキルはガイドだけが根拠になること）を「1」のメモに書いた

### 工程2 まとめ資料

- 担当：Claude（スキルごとにサブエージェント）
- 読むもの：`docs/authoring/notes.md`、まとめ資料とサブエージェントへの指示のひな形、`exam.md`、資料の索引と `chunks/`
- 書くもの：`notes/00-exam.md`（最初の分野のときだけ）、`notes/ts/<スキル>.md`
- 終わりの条件：その分野のすべてのスキルのまとめ資料がある

### 工程3 差の確認

- 担当：Claude。**ユーザーの確認はない**（決まりで決まらない差が出たときだけ相談する）
- 読むもの：`docs/authoring/authoring-guide.md` の差の扱い、`docs/authoring/notes.md` の差の節と Question angles の節
- 書くもの：`notes/ts/<スキル>.md` の差の節（CHANGED の行だけ）を確かめ直し、何問にもまたがる条件を Question angles の節に書く
- 終わりの条件：その分野の CHANGED の行をすべて確かめた。相談の要る差がない（あれば相談して「2」に記録した）

### 工程4 計画

- 担当：Claude（サブエージェント）
- 読むもの：`docs/authoring/plan.md`、`docs/authoring/checks.md`（計画の確認）、`exam.md`、`targets.json`、まとめ資料
- 書くもの：`plan/d<N>/<問題ID>.json`。差の区分が「ガイドに沿った」問題があれば、「注意」の英文
- 終わりの条件：その分野の問題数がそろい、計画の確認のツールにエラーがない

### 工程5 試作

- 担当：Codex が英文を書き、Claude がレビューする。合格したら Codex が和訳し、Claude がクロスレビューしてから、ユーザーが作風を確かめる（関門②。反映するまで工程6に進まない）
- 読むもの：Claude は `docs/authoring/` の `batches.md`、`review.md`、`checks.md`。Codex は指示書、`docs/authoring/authoring-guide.md`、`exam.md`、まとめ資料、計画。和訳は工程7の文書
- 書くもの：Codex の指示書（`docs/tasks/codex-<番号>-*.md`）、問題とその和訳（`data/questions/<試験ID>/`。Codex）、`review/pilot.md`、`review/verdicts.json`、`review/realism.json`。関門②の指摘は `exam.md`・`docs/authoring/checks.md`（・計画）に反映する
- 終わりの条件：試作の問題がレビューで合格し、ユーザーが作風を確かめ、指摘を反映した

### 工程6 量産

- 担当：Claude が指揮役（まとめ資料・計画・レビュー、Codex の起動）、Codex が英文と直し、ユーザーが抜き取りで作風を確かめる（関門③。作業は止めない）
- 読むもの：`docs/authoring/` の `batches.md`、`review.md`、`checks.md`。分野の最初に工程2〜4の手順書
- 書くもの：分野ごとの工程2〜4の成果物、バッチの指示書、問題、`review/<バッチ>.md`、`review/verdicts.json`、`review/realism.json`、`review/supplements.md`
- 終わりの条件：`targets.json` のすべての問題が合格した（`review/verdicts.json`）。関門③の指摘を反映した

### 工程7 和訳

- 担当：Codex が和訳と直し、Claude がクロスレビューして `checked` を付け、ユーザーが和訳を確かめる（関門④。確かめるまで公開しない）
- 読むもの：`docs/authoring/translation.md`、`docs/translation-guide.md`、`docs/glossary.md`、`review/supplements.md`、`review/translation-notes.md`
- 書くもの：和訳の指示書と直しの指示書、`ja`（Codex）、`ja.status` の `checked`（Claude）、`review/translation.md`
- 始める時期：試作の和訳は工程5で行う。量産は、合格したバッチから、工程6と並行して始めてよい（関門③で見せる問題は先に訳す）
- 終わりの条件：すべての問題の `ja.status` が `checked` 以上で、ユーザーが和訳を確かめた

### 工程8 公開

- 担当：Claude がチェックリストを確かめて変える箇所を用意し、ユーザーが `main` にマージする
- 読むもの：`docs/authoring/release.md`
- 書くもの：マージの順番の案、`NOTICE.md`・リポジトリ直下の `README.md` のライセンス表示、`AGENTS.md` の試験の一覧の状態、`data/editions.json`、（改訂なら）旧版の `edition.until`
- 終わりの条件：ユーザーが `main` にマージし、GitHub Pages に出た

### 工程9 振り返り

- 担当：Claude が案を作り、共通の取り決めを変えるときはユーザーが承認する
- 読むもの：`docs/authoring/release.md` の振り返りの節、`log.md`、`exam.md`、`review/`、このファイル
- 書くもの：`docs/authoring/` の手順書、`checks.md`、`templates/`（このひな形と、`exam.md` の項目の候補を含む）への反映
- 終わりの条件：上げるものを反映した（または、ないと「2」に記録した）。「1」の工程をすべて「完了」にした
