# codex-270：Claude Certified Developer – Professional の和訳（h9。作り直した2問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`4e852112c331345f3f6c6bda63f4763ea7e8914b`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d5/ccdvp-og-5.3-002.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-004.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（h9-1。2問）
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| standard error | 標準誤差 | |
| cluster (the standard error) by … | （標準誤差を）…ごとにクラスター化する | 統計の文脈 |
| branch ruleset | ブランチルールセット | GitHub の保護の設定 |

- 気をつけること：2問とも、同じ問題ID で、いちから作り直した。前の訳は使わない。問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| h9-1 | 完了 | 2問 | 0.493／0.500（差 -1.3%） | 1/2（50%）／1/2（50%）。増加0ポイント | 作り直した英文から全欄を新訳し、`draft` にした。指定の3語に加え、paired comparison＝「対応のある比較」を用語集に追加。選択肢は両方の目安内（2問のため参考値）。意味の説明や、どのブランチの `REVIEW.md` が読まれるかの補足は足していない。判断に迷った訳はなし。 |

- 開始時に未コミットの変更はなく、2問とも `todo` だった。`app/ccdv-p-batches` の `427865d4` を取り込んでから作業した。
- 2問とも、問題文・全選択肢・`note`・解説を英文と照合した。問題ファイルの差分は `ja` だけ。
- `./dev translate check docs/tasks/codex-270-ccdv-p-translate-h9.md`：指摘なし。
- `./dev check`：315テスト、データ検証、ビルドが成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：終了コード0、エラー0件、警告129件。

英文についての申し送り（英文は直さない）：

- なし
