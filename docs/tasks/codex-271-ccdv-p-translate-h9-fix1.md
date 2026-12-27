# codex-271：Claude Certified Developer – Professional の和訳を直す（h9、1回目）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`993932b7ef66f140cb7e8a8e675e776ed86cb054`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d8/ccdvp-og-8.2-004.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-8.2-004` | `question` | 訳語 | 要修正 | the root `REVIEW.md` ／ adds a sample route breaking both | ルートの `REVIEW.md` ／ 両方のルールに違反するサンプルのルートを追加しています | *root* と *route* が、どちらも「ルート」になっている。「リポジトリのルートにある `REVIEW.md`」／「両方のルールに違反するサンプルの API ルート（route）を追加しています」 |
| 2 | `ccdvp-og-8.2-004` | `d.text` | 訳語 | 要修正 | Put the timeout review rule in a `REVIEW.md` in the sample route's directory on the trial branch, so that it adds a check for changes there. | サンプルのルートのディレクトリ内の変更に対するチェックが…そのディレクトリの `REVIEW.md` に…置く | 「サンプルのルートディレクトリ」と読め、1の `REVIEW.md` と同じ場所だと誤解する。*a* `REVIEW.md` は新しく置くファイル。例：「サンプルの API ルートのディレクトリ内の変更に対するチェックが追加されるように、試行用のブランチで、そのディレクトリに `REVIEW.md` を置き、タイムアウトのレビュールールを書く」 |

`docs/glossary.md` に、*route*（API の文脈）＝「API ルート」（*root* の「ルート」と同じ問題に出るときは「API ルート（route）」）を足す。

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | 問題文の root を「リポジトリのルートにある」、route を「API ルート（route）」にし、場所と API のルートを区別した。 |
| 2 | 案のとおり | 選択肢 d を「サンプルの API ルートのディレクトリ」とし、その場所に `REVIEW.md` を置いてルールを書く動作が伝わる形にした。 |

- 修正は1問・2か所。`ja.status` は `draft` のまま。指定外の欄・英文・`supplement` は変更していない。`docs/glossary.md` に route（API の文脈）の訳語を追加した。
- `./dev translate check docs/tasks/codex-271-ccdv-p-translate-h9-fix1.md`：内容の指摘なし。選択肢の日本語÷英語の平均は正解 0.531、誤り 0.631、差 -15.8%（目安±6%の外）。正解が最長の割合は日本語 0/1、英語 1/1、差 -100ポイントで目安内。対象が1問のため参考値とし、英文に対応する語句を足したり落としたりせず残した。修正前も平均の差は -13.1%で目安外だったが、d の場所と動作を明確にする今回の修正で差が広がった。
- 英文についての申し送り・判断に迷った点はなし。
- 検証：`./dev check` は315テスト・データ検証・ビルドがすべて成功。`./dev py tools/check_ccar_f.py --exam ccdv-p -q` はエラー0件・警告129件で終了コード0。`git diff --check` も成功。
