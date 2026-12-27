# codex-267：Claude Certified Developer – Professional の和訳（midcheck。途中の作風の確認に使う8問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`62d0c7a2c8ca8964473161f1c1118b4032a7bb1a`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-010.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-004.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-007.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：midcheck の1つだけ（8問）
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| supervisor (agent) | スーパーバイザー | 人の上司と読めるときは「スーパーバイザーエージェント」 |
| graceful degradation | グレースフルデグラデーション | 解説と補足だけに出る |
| evaluation gate | 評価ゲート | |

- 気をつけること：なし（どの回でも同じことと、問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| midcheck | 完了 | 8問 | 0.479／0.456（差 +4.9%。目安内） | 2／8（25%）／0／8（0%）。+25ポイントで目安外 | 全問 draft。指定の3語を反映し、関連する訳語も追加。最長割合の外れは下記。 |

- 開始時点に未コミットの変更はなく、対象8問はすべて `todo` だったため、一覧の先頭から訳した。`app/ccdv-p-batches` の `eb5d384e` を取り込み、取り込み後の手順と申し送りを読んだ。
- 問題文・全選択肢・全 `note`・解説を英文と並べて読み直した。英文、正解、参照先、`supplement` は変更していない。
- 選択肢の長さの目安：日本語で正解が最長になったのは `ccdvp-og-5.1-007` と `ccdvp-og-7.1-006`。前者はエージェント自体のループとプロンプト・ツール・ターン数の上限を列挙する部分、後者は判定がない場合の削除のブロック・読み取りの継続・後日のレビュー用の記録を並べる部分が日本語では長くなる。各問の誤りの選択肢も、条件、対象、目的を落としていないことを確認した。長さを合わせるための加筆・省略はせず、+25ポイントの外れを残した。累計8問なので参考値。
- 訳語の判断：`graceful degradation` は既存の「適切な機能の縮退」と今回の指定が異なるため、今回の指定「グレースフルデグラデーション」を採用し、訳語表に以前の訳も記録した。既訳の問題は変更していない。`suite` と `customer lookup tool` は、既存の一般訳「評価セット」「照会」に対して問題別の申し送りが「スイート全体」「顧客検索ツール」だったため、今回の問題では申し送りを採用し、訳語表に適用する文脈を記録した。
- 訳語表：指定の `supervisor (agent)`、`graceful degradation`、`evaluation gate` のほか、`judge model`、`masking`、`trace store`、`screening service / verdict`、`customer lookup tool`、`primary model` を追加・整理した。`supervisor` は初出を「スーパーバイザーエージェント」とし、以後は「スーパーバイザー」とした。
- 検証：`./dev translate check docs/tasks/codex-267-ccdv-p-translate-midcheck.md` は指摘なし（上記の長さの参考値を除く）。`./dev check` は315テスト・データ検証・ビルドに成功。`./dev py tools/check_ccar_f.py --exam ccdv-p -q` はエラー0件、警告25件。作成途中の問題数・計画の配分などに関する警告は残る。

英文についての申し送り（英文は直さない）：

- なし
