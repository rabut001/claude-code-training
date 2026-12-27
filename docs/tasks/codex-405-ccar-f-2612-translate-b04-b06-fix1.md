# codex-405：Claude Certified Architect – Foundations（v1.2）の和訳を直す（b04〜b06 の10問のうち5問、1回目）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`90a99a27574c72e91fdce344072362a6ff0e3d6f`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccar-f-2612/d2/ccarf2612-og-2.1-009.json
data/questions/ccar-f-2612/d2/ccarf2612-og-2.2-003.json
data/questions/ccar-f-2612/d4/ccarf2612-og-4.4-004.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.1-006.json
data/questions/ccar-f-2612/d5/ccarf2612-og-5.6-004.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccarf2612-og-2.1-009` | a.text | 直訳調 | 任意 | let the agent request runs from before a failure began | 失敗の始まりより前の実行をリクエストできる状態にする | 「失敗の始まりより前の実行を、ツールに要求できる状態にする」（テストの実行を頼む、と読めないようにする） |
| 2 | `ccarf2612-og-2.2-003` | question | 直訳調 | 任意 | The team wants it to ask customers to check the address. | チームは、顧客にアドレスの確認を求めてほしいと考えています。 | チームは、エージェントが顧客にアドレスの確認を求めるようにしたいと考えています。 |
| 3 | `ccarf2612-og-4.4-004` | b.text | 直訳調 | 任意 | puts the amount in Schedule 3, and the file the pipeline received ends before the schedules | 金額を別紙3に記載しているのに、…別紙の前で終わっているため | 英文は *and* なので、逆接にしない：「金額を別紙3に記載しており、パイプラインが受け取ったファイルは別紙の前で終わっているため」 |
| 4 | `ccarf2612-og-5.1-006` | d.note | 直訳調 | 任意 | shorter tool results do not bring any earlier message back | ツール結果を短くしても、それ以前のメッセージは戻りません | 「ツール結果を短くしても、含まれなくなった以前のメッセージは戻りません」（「それ」の指すものが分からないため） |
| 5 | `ccarf2612-og-5.6-004` | question、c.text | 訳語 | 要修正 | two official sources disagree / all sources agree on / the cited source | 2つの公式資料で食い違う／すべての資料で一致している／引用元の資料 | 同じ問題のほかの *source*（出典）とそろえる：「2つの公式な出典で食い違う」「すべての出典で一致している」「引用された出典」 |
| 6 | `ccarf2612-og-5.6-004` | question | 直訳調 | 任意 | The coordinator has decided which conflicts the report should present as contested. | 調整役は、…提示すべきか決めています。 | 「すでに決めています」（*has decided*。もう決まったことだと分かるようにする） |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | a.text の要求先を「ツールに」と明示し、過去の実行を取得する意味を保った。他の欄は変更なし。 |
| 2 | 案のとおり | question の it がエージェントを指すことを明示した。他の欄は変更なし。 |
| 3 | 案のとおり | b.text の and を「記載しており」と訳し、英文にない逆接を除いた。他の欄は変更なし。 |
| 4 | 案のとおり | d.note の earlier message を「含まれなくなった以前のメッセージ」とし、指すものを明確にした。他の欄は変更なし。 |
| 5 | 案のとおり | question の2か所と c.text の source を「出典」にそろえた。他の欄はすでに「出典」でそろっているため、変更なし。 |
| 6 | 案のとおり | question を「すでに決めています」とし、調整役の判断が済んでいることを示した。他の欄は変更なし。 |

- 5問・6指摘（6欄）を修正。対象の `ja.status` はすべて `draft`。英文・正解・補足は変更なし。新しい訳語の追加なし。判断に迷って残した点はなし。
- 開始時に未コミット変更はなかった。`app/ccar-f-2612-batches` を `feb14903` まで取り込んだ。
- バッチごとのコミット：b04（2問）`ccb39b70`、b05（1問）`90ce8613`、b06（2問）`61f15150`。
- 各バッチの修正後に、指示書全体の5問で和訳チェックを実行し、いずれも指摘なし。最終の選択肢の日本語÷英語の平均は正解0.439／誤り0.458（差 -4.3%）、正解が最長の割合は日本語1/5／英語2/5（-20ポイント）。目安の外れなし。5問のため参考値。
- Docker ソケットへの接続が権限エラーになったため、AGENTS.md「5」の例外に従い Linux 側の `python3` で実行した。各バッチで `./dev check` 相当のデータエラー確認・全326テスト・データ検証・ビルドと、`tools/check_ccar_f.py --exam ccar-f-2612 -q` が成功。データ検証には CCDV-P が0問という警告1件、作問チェックには警告21件があり、いずれもエラー0件。
- 取り込み直後との差分を確認し、変更は指定の5問の `ja` と、この指示書の「状態」「作業メモ」だけ。push と、指定ブランチ以外のマージは行っていない。

英文についての申し送り（英文は直さない）：

- なし
