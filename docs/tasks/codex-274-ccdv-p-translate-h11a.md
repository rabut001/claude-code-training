# codex-274：Claude Certified Developer – Professional の和訳（h11 の先の4問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`772fc9686f28878246c60bf25270561b437c7474`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.3-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-009.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-002.json
data/questions/ccdv-p/d5/ccdvp-og-5.2-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（h11a-1）
- どれも、同じ問題ID で、いちから作り直した。前の訳は使わず、全部の欄を訳す
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| h11a-1 | 完了 | 4問 | 0.496／0.503（差 -1.4%） | 25%／75%（差 -50ポイント） | 作り直された英文から全欄を新規に和訳し、全問を英文と照合。4問なので長さの数値は参考値。目安の外れなし。追加した訳語：request handler、persistent disk、shared session store、sandbox、contextual embeddings、contextual BM25、agreement（採点）、thinking。contextual embeddings／contextual BM25 は「コンテキスト付き埋め込み」／「コンテキスト付き BM25」とし、仕組みの説明は足していない。 |

- 開始時点に前回の未コミット変更はなく、対象4問はすべて `todo`。指定の `app/ccdv-p-batches` を取り込み、一覧の順に全欄を訳して `draft` にした。
- `./dev translate check docs/tasks/codex-274-ccdv-p-translate-h11a.md`：4問、指摘なし。
- `./dev check`：315テスト、データ検証、ビルドがすべて成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、警告138件。変更は `ja` だけなので、計画・英文に関する既存の警告はそのまま。

英文についての申し送り（英文は直さない）：

- なし
