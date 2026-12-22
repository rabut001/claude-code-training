# <試験名>（`<試験ID>`）：作問の流れと進み具合【部分更新】

- 状態：作業中
- 進め方：**部分更新**（改訂で、旧版の問題を引き継ぎ、変わったところだけ足す・直す・外す）
- 旧版：`<旧版の試験ID>`。**この試験は新しい試験ID**で作り、旧版の試験と問題は変えずに残す
- 作業中はこのファイルを見る。ここには、工程ごとの担当・読むもの・書くもの・終わりの条件だけを書く。やり方は `docs/authoring/` の手順書にある
- `docs/authoring/` で始まらないパスは、ことわりがなければこのフォルダ（`docs/<試験ID>/`）からの相対

## 1. 進み具合

| # | 工程 | 状態 | ブランチ | 終わった日 | メモ |
|---|---|---|---|---|---|
| 0 | 取り決め（関門①） | 未着手 | | | |
| 0-2 | 旧版の問題の仕分け | 未着手 | | | |
| 1 | 資料 | 未着手 | | | |
| 2 | まとめ資料 | 未着手 | | | |
| 3 | 差の確認と、残す問題の確認 | 未着手 | | | |
| 4 | 計画 | 未着手 | | | |
| 6 | 作問とレビュー（関門③） | 未着手 | | | |
| 7 | 和訳（関門④） | 未着手 | | | |
| 8 | 公開 | 未着手 | | | |
| 9 | 振り返り | 未着手 | | | |

番号は全更新とそろえている（手順書が工程の番号で書いてあるため）。5は全更新だけの工程なので、欠番。

## 2. 決めたことと、関門の記録

| 日付 | 工程・関門 | 決めたこと |
|---|---|---|
| | | |

作業中に気づいたことは `log.md` に書く。

## 3. 流れ

```
工程0 取り決め ─(関門① 承認)→ 0-2 旧版の問題の仕分け（残す・直す・外す・足す）
  → 1 資料 → 2 まとめ資料 → 3 差の確認と、残す問題の確認 → 4 計画   …変わったスキルと、足す・直す問題だけ
  → 6 作問・レビュー・直し ─(関門③ 抜き取り。作業は止めない)          …足す・直す問題だけ
  → 7 和訳 → Claude のクロスレビュー（checked） ─(関門④ 和訳)          …足す・直す問題だけ
  → 8 公開（ユーザーが main にマージ）
  → 9 振り返り（共通の手順・checks.md・ひな形に上げるものを反映）
```

- **工程1〜7の対象は、工程0-2で作る `triage.md` の一覧だけ。** 手順書は「対象のスキルと問題」への手順として読む。
- 旧版から何をどう引き継ぐかは、`docs/authoring/update.md` に従う。

## 4. 工程ごとの中身

### 工程0 取り決め

- 担当：Claude が案を作り、ユーザーが承認する（関門①。承認まで工程0-2に進まない）
- 読むもの：`docs/authoring/setup.md`、公式の資格ページからたどった最新の試験ガイド、旧版の試験ガイド、`exam.md`、`targets.json`、`data/exams/<旧版の試験ID>.json`、`AGENTS.md` の試験の一覧
- 書くもの：旧版のものをもとにした `exam.md`、`exam.json`、`targets.json`、新しい試験の `data/exams/<試験ID>.json`、このファイルの「2」。`AGENTS.md` の試験の一覧に1行足す
- 終わりの条件：ユーザーが承認し、「2」に記録した。`./dev check` が通る

### 工程0-2 旧版の問題の仕分け

- 担当：Claude
- 読むもの：`docs/authoring/update.md`、新旧の試験ガイドの比較、旧版の問題と計画
- 書くもの：`triage.md`（旧版の全問の残す・直す・外すと、足す問題、対象のスキルの一覧）
- 終わりの条件：旧版の全問を仕分け、対象のスキルと問題が決まった。足す・直す・外す問題の合計が旧版の問題数の約3割を超えたら、全更新に切り替えるかをユーザーに確かめた

### 工程1 資料

- 対象：`triage.md` の対象のスキル
- 担当：Claude
- 読むもの：`docs/authoring/sources.md`、`exam.md` の資料の範囲、旧版の台帳
- 書くもの：`sources.md`（台帳）、`.cache/<試験ID>/sources/`（git の外）
- 終わりの条件：対象のスキルの資料をすべて取得した

### 工程2 まとめ資料

- 対象：`triage.md` の対象のスキル
- 担当：Claude（スキルごとにサブエージェント）
- 読むもの：`docs/authoring/notes.md`、まとめ資料とサブエージェントへの指示のひな形、`exam.md`、旧版のまとめ資料、資料の索引と `chunks/`
- 書くもの：`notes/00-exam.md`、`notes/ts/<スキル>.md`
- 終わりの条件：対象のすべてのスキルのまとめ資料が、新しい試験ガイドに合っている

### 工程3 差の確認と、残す問題の確認

- 担当：Claude。決まりで決まらない差が出たときだけ、ユーザーに相談する
- 読むもの：`docs/authoring/authoring-guide.md` の差の扱い、`docs/authoring/notes.md` の差の節、`docs/authoring/update.md` の残した問題の確認
- 書くもの：対象のスキルの差の節と Question angles の節。残す問題のうち、直すことになったものを `triage.md` に反映する
- 終わりの条件：対象のスキルの CHANGED の行をすべて確かめた。残す問題が、新しい試験ガイドと食い違わない

### 工程4 計画

- 対象：`triage.md` の足す問題と、計画から直す問題
- 担当：Claude（サブエージェント）
- 読むもの：`docs/authoring/plan.md`、`docs/authoring/checks.md`（計画の確認）、`exam.md`、`targets.json`、まとめ資料、同じスキルの残す問題（内容が重ならないように見る）
- 書くもの：`plan/d<N>/<問題ID>.json`。差の区分が「ガイドに沿った」問題があれば、「注意」の英文
- 終わりの条件：対象の計画がそろい、計画の確認のツールにエラーがない

### 工程6 作問とレビュー

- 対象：`triage.md` の足す・直す問題
- 担当：Claude が指揮役（レビュー、Codex の起動）、Codex が英文と直し、ユーザーが作風を確かめる（関門③。作業は止めない）
- 読むもの：Claude は `docs/authoring/` の `batches.md`、`review.md`、`checks.md`。Codex は指示書、`docs/authoring/authoring-guide.md`、`exam.md`、まとめ資料、計画
- 書くもの：バッチの指示書（`docs/tasks/codex-<番号>-*.md`）、問題（`data/questions/<試験ID>/`。Codex）、`review/<バッチ>.md`、`review/verdicts.json`、`review/realism.json`、`review/supplements.md`
- 終わりの条件：対象のすべての問題が合格した。残す問題と合わせて、`targets.json` の問題数がそろった。関門③の指摘を反映した

### 工程7 和訳

- 対象：`triage.md` の足す・直す問題
- 担当：Codex が和訳と直し、Claude がクロスレビューして `checked` を付け、ユーザーが和訳を確かめる（関門④。確かめるまで公開しない）
- 読むもの：`docs/authoring/translation.md`、`docs/translation-guide.md`、`docs/glossary.md`、`review/supplements.md`、`review/translation-notes.md`
- 書くもの：和訳の指示書と直しの指示書、`ja`（Codex）、`ja.status` の `checked`（Claude）、`review/translation.md`、`review/translation-checked.json`
- 終わりの条件：残す問題も含むすべての問題の `ja.status` が `checked` 以上で、ユーザーが対象の和訳を確かめた

### 工程8 公開

- 担当：Claude がチェックリストを確かめて変える箇所を用意し、ユーザーが `main` にマージする
- 読むもの：`docs/authoring/release.md`
- 書くもの：マージの順番の案、`NOTICE.md`・リポジトリ直下の `README.md` のライセンス表示、`AGENTS.md` の試験の一覧の状態、`data/editions.json`、旧版の `edition.until`
- 終わりの条件：ユーザーが `main` にマージし、GitHub Pages に出た。旧版の試験も、引き続き開ける

### 工程9 振り返り

- 担当：Claude が案を作り、共通の取り決めを変えるときはユーザーが承認する
- 読むもの：`docs/authoring/release.md` の振り返りの節、`log.md`、`exam.md`、`triage.md`、`review/`、このファイル
- 書くもの：`docs/authoring/` の手順書、`checks.md`、`templates/` への反映。「約3割」の目安が合っていたかも見る
- 終わりの条件：上げるものを反映した（または、ないと「2」に記録した）。「1」の工程をすべて「完了」にした
