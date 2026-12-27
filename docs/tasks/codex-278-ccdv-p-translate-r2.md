# codex-278：Claude Certified Developer – Professional の和訳（残りの2回目：直した2問、1.4、2.1、2.2 の前半）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`43c293fdd2fdb16e87ea9f256f62ab10c2ece0d6`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d3/ccdvp-og-3.2-007.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-002.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-004.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-005.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-006.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-008.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-006.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-007.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-009.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-010.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-006.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（r2-1）
- 6.1-003 は、英文の問題文と b の `note` を直した。今ある `ja` は古い英文の訳なので、全部の欄を今の英文に合わせて訳し直す。ほかは初めて訳す
- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| r2-1 | 完了 | 19問（初訳18問・訳し直し1問。1つ選ぶ18問・複数選ぶ1問） | 0.487／0.478（差 +2.0%、目安内） | 3/18（16.7%）／2/18（11.1%）（約 +6ポイント、目安内） | 全問 `draft`。英文と全欄を照合。残した目安の外れなし。用語表に5項目追加。訳の判断と検証結果は下記。 |

### 作業内容・判断

- 指定の順に18問を初めて訳し、6.1-003 は現在の英文に合わせて全欄を訳し直した。問題の `ja` 以外（`supplement` を含む）は変更していない。ドロップダウンと「注意」の受け渡しはなし。
- 6.1-003 は、大きい修正のテスト結果と2種類の案件の要約の判定の両方で、大きいモデルとの比較を明記した。要約を送り出したあとに人が一部を抜き出して判定する順序を保ち、問題文には、不合格の要約が検証済みだったとは加えていない。
- 3.2-007 は、翌日の同じ問い合わせで分かったのが、前日の異常の最初の1時間からの使用量だと読める形にした。問い合わせ時点の遅れの原因は問題文に補っていない。
- ramp limit は「使用量の増加速度の制限」とし、使用量の水準に対するレート制限と区別した。1.4-004 の memory tool と memory store は「メモリーツール」「メモリーストア」に分けた。
- 用語表に追加した5項目：cache lifetime、operator priority、memory tool、programmatic tool calling、ramp limit。
- 再照合で、1.4-006 の c の never を「決して」で明示し、3.2-007 の c は「検査するように」として原文にない可能の表現を除いた。長さを合わせるための加除はしていない。
- 作業開始時のブランチは指示どおりで、未コミット変更はなかった。この指示書の前回実行による未完了の変更は見つからなかった。`app/ccdv-p-batches` を取り込み、取り込み済みコミット `61e1187637c7efa5517fb0a912e5e80934f29ec0` を変更範囲の比較基準にした。

### 検証

- `./dev translate check docs/tasks/codex-278-ccdv-p-translate-r2.md`：19問、指摘0件。長さの目安は上表のとおり。
- `./dev check`：315テスト成功、データ検証・ビルド成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：終了コード0、エラー0件、警告138件（前回の指示書 codex-277 と同数）。英文・計画は変更していない。
- 取り込み済みコミットの JSON と比較し、19問がすべて `draft` で、問題の `ja` 以外に差分がないことを確認した。変更ファイルは指定の19問・この指示書・用語表だけ。
- `git diff --check`：成功。

英文についての申し送り（英文は直さない）：

- なし
