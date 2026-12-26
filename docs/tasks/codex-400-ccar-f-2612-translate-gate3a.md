# codex-400：Claude Certified Architect – Foundations（v1.2）の和訳（関門③の1回目の2問）

- 状態：作業中
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`ca93e2d42c2ae33f95115e52e897e7afe43f69f3`
- 最初の1回だけ：なし（ブランチは作ってある）

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccar-f-2612/d3/ccarf2612-og-3.1-008.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.3-004.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：2問とも b01。1つにまとめる
- 足してほしい訳語（`docs/glossary.md`）：なし
- 気をつけること：なし（`docs/ccar-f-2612/review/translation-notes.md` の「1」「2」を見る）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| b01（2問） | 完了（draft） | 2問 | 0.502／0.557（差 -9.8%） | 0/2（0%）／1/2（50%） | `generator`＝「生成ツール」を用語集に追加。選択肢の比は±6%の目安外。2問のため参考値として扱い、全選択肢を英文と照合した。特に3.3-004の正解は「コードの一部ではなく、すべてに適用する規約」と自然に訳せる一方、誤りの選択肢にはストーリーとの対比や追加指示があり、日本語での長さの比が異なる。長さを合わせるための加筆・省略は行わなかった。 |

- 開始時に前回の未コミット変更がないことを確認。指定ブランチを `2457c838` まで取り込んで作業した。
- 一覧順に2問の問題文・選択肢・各解説・全体解説を和訳し、英文と照合した。両問とも `ja.status` は `draft`。
- `./dev translate check docs/tasks/codex-400-ccar-f-2612-translate-gate3a.md`：訳文の指摘なし。長さの比の目安外は上記のとおり。
- `./dev check`：326テスト成功、検証・ビルド成功。作成中の試験の問題数に関する既存の警告2件あり。
- `./dev py tools/check_ccar_f.py --exam ccar-f-2612 -q`：エラー0件、警告15件（作成中の計画・配分に関するもの）。
- `git diff --check`：問題なし。英文など `ja` 以外の問題データは変更していない。

英文についての申し送り（英文は直さない）：

- なし
