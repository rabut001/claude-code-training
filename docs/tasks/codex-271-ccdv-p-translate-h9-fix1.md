# codex-271：Claude Certified Developer – Professional の和訳を直す（h9、1回目）

- 状態：未着手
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
