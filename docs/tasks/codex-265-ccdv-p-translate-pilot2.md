# codex-265：Claude Certified Developer – Professional の和訳（pilot、作り直した7問）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`9089946e211e984b684469dbbf9ba9f0ab0985a6`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-002.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：pilot の1つだけ（7問）
- 7問とも、`codex-263` で訳した英文とは別の話に作り直した。前の訳は使わずに、新しく訳す
- 足してほしい訳語（`docs/glossary.md`）：次の表

| 英語 | 訳語 | メモ |
|---|---|---|
| backpressure | バックプレッシャー | |
| hybrid search | ハイブリッド検索 | |
| agentic search | エージェント型検索 | 公式の日本語版ガイドに合わせる |
| failover | フェイルオーバー | *fallback*（フォールバック）と区別する |
| gateway | ゲートウェイ | |
| autoscaler | オートスケーラー | |

- 気をつけること：なし（どの回でも同じことと、問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`）

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| pilot | 完了 | 7問（単一選択6問、複数選択1問） | 正解0.490／誤り0.486（差+0.8%、目安内） | 日本語2/6（33.3%）／英語4/6（66.7%）、差-33ポイント（目安内） | 7問を新しい英文から訳し、すべて draft。指定の6語（backpressure、hybrid search、agentic search、failover、gateway、autoscaler）を用語集に追加。累計が10問未満のため、長さの数値は参考値。 |

- 開始時の未コミット変更はなし。指定ブランチを取り込んだあとは、7問とも `ja.status` が `todo` だったため、一覧の先頭から新しく訳した。
- 全7問を英文と並べて読み直した。`2.4-002` の *complete answers* は「必要な情報がすべて揃った回答」とし、問題文内で統一した。*the others* はバッチの記録も含む「それ以外の記録」、*which mention matters varies by case* は「どの出来事が手がかりになるかは案件によって違う」とした。
- `./dev translate check docs/tasks/codex-265-ccdv-p-translate-pilot2.md`：7件、指摘なし。選択肢の長さの目安の外れはなし。
- `./dev check`：310テスト成功、検証・ビルド成功。検証の警告1件は、作成中の `ccdv-p` が予定180問に対して7問であること。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、警告4件。
- 最初の Docker 呼び出しは接続権限エラーだったため、和訳チェックを `python3 tools/author_translate.py check` でも実施した。その後は Docker が動作し、上記3つの指定コマンドはすべてコンテナで成功した。
- 問題ファイルで変更したのは一覧の7問の `ja` のみ。英文・正解・補足は変更していない。

英文についての申し送り（英文は直さない）：

- なし
