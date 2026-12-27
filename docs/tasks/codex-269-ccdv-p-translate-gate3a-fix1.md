# codex-269：Claude Certified Developer – Professional の和訳を直す（gate3a と、midcheck の残り2問、1回目）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`0e6827895bd74f2c32535bb0f04ba191f2278e55`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-004.json
data/questions/ccdv-p/d2/ccdvp-og-2.3-006.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-003.json
data/questions/ccdv-p/d3/ccdvp-og-3.3-007.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-005.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-006.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-004.json
data/questions/ccdv-p/d5/ccdvp-og-5.1-006.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-002.json
data/questions/ccdv-p/d6/ccdvp-og-6.1-003.json
data/questions/ccdv-p/d6/ccdvp-og-6.2-002.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-001.json
data/questions/ccdv-p/d7/ccdvp-og-7.1-006.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-5.1-006` | `c.note` | 誤訳 | 要修正 | Each interval includes the shared difficulty of the reports | 各区間にはレポートに共通する難しさの影響が含まれるため | 「各区間には、両方のプロンプトに共通する、レポートの難しさの影響が含まれるため」（*shared* は2つのプロンプトの間で共通） |
| 2 | `ccdvp-og-4.2-006` | `c.text` | 誤訳 | 要修正 | Claude loads only the Skill's name and description here, and not the earlier instructions. | Claude がここで読み込むのは今も Skill の名前と説明だけで | 「今も」を取る。この選択肢に *still* はない（a・b・d にはある） |
| 3 | `ccdvp-og-1.1-004` | `question`、`a.text`、`b.text`、`c.text`、`d.text` | 文体 | 要修正 | category | カテゴリ | 「カテゴリー」（長音を付ける。`docs/translation-guide.md` の「4」）。その問題の全部の欄で |
| 4 | `ccdvp-og-4.2-005` | `question`、`b.text`、`b.note`、`c.text`、`d.text`、`explanation` | 文体 | 要修正 | entry | エントリ | 「エントリー」。申し送りも直した。その問題の全部の欄で |
| 5 | `ccdvp-og-4.2-006` | `d.note` | 文体 | 要修正 | entry | エントリ | 「エントリー」 |
| 6 | `ccdvp-og-7.1-006` | `explanation` | 文体 | 要修正 | entry | エントリ | 「エントリー」 |
| 7 | `ccdvp-og-6.1-003` | `question` | 直訳調 | 要修正 | high for the tests and for the classifier on summaries, but near zero for the judge and for the classifier on code fixes | テストと要約の分類器では高い一方、採点役とコード修正の分類器ではほぼ0です | 「テストと、要約に対する分類器では高い一方、採点役と、コード修正に対する分類器ではほぼ0です」（「テストと要約の、分類器」と読ませない。正解を決める事実） |
| 8 | `ccdvp-og-3.3-007` | `question` | 直訳調 | 任意 | no two spans share a trace | 同じトレースを共有するスパンは2つとありません | 「同じトレースを共有するスパンの組は1つもありません」 |
| 9 | `ccdvp-og-6.2-002` | `question` | 直訳調 | 任意 | no two of them overlap | 時間が重なっているものは2つとありません | 「互いに時間が重なっているものは1組もありません」 |
| 10 | `ccdvp-og-3.3-007` | `question` | 直訳調 | 任意 | Which change makes the chart correct for each type? | 種類ごとのグラフを正しくする変更はどれですか？ | 「どの種類についてもグラフを正しくする変更はどれですか？」（グラフは1つ） |
| 11 | `ccdvp-og-3.3-007` | `d.text` | ヒント | 任意 | take its outcome from the batch's results | その最終的な成否を取る | 「その成否を取る」（*final* は選択肢にない。`d.note` と解説は今のまま） |
| 12 | `ccdvp-og-2.4-003` | `question` | 直訳調 | 任意 | …still writes a plausible answer, although its prompt tells it to say when the manuals have no answer | Claude はもっともらしい回答を書きます。プロンプトでは、…伝えるよう指示しています。 | *although* のつながりを出す。例：「プロンプトでは、マニュアルに答えがないときはその旨を伝えるよう指示しているのに、Claude はもっともらしい回答を書きます」 |
| 13 | `ccdvp-og-2.3-006` | `c.text` | 直訳調 | 任意 | Have the application call the tool through an MCP client of its own | アプリケーション自身の MCP クライアントを通じてツールを呼び出し | 「アプリケーションが、自身の MCP クライアントを通じてツールを呼び出し」（だれが呼び出すかを出す。d とそろう） |
| 14 | `ccdvp-og-4.2-005` | `b.text` | 直訳調 | 任意 | for each tool on the server that changes stock today | 現時点でサーバー上にある在庫を変更するツールそれぞれに | 「サーバーのツールのうち、現時点で在庫を変更するものそれぞれに」 |
| 15 | `ccdvp-og-4.2-005` | `d.note` | 直訳調 | 任意 | the tool that is known to work | 動作が分かっているツール | 「正常に動作すると分かっているツール」 |
| 16 | `ccdvp-og-5.3-002` | `d.text` | 直訳調 | 任意 | Weight each intent's mean by the number of its conversations that the judge scored | 採点役が採点した会話の意図ごとの件数で、その意図の平均に重みを付け | 「各意図の会話のうち採点役が採点した件数で、その意図の平均に重みを付け」（c と形がそろう） |
| 17 | `ccdvp-og-5.1-004` | `question` | 直訳調 | 任意 | Code checks confirm the format and the required fields within moments. ／ To avoid the wait, developers have begun to skip the suite, and one release that had never been evaluated gave users poor answers. | 「短時間で」「提供してしまいました」 | 「ごく短時間で」「返しました」 |
| 18 | `ccdvp-og-7.1-001` | `b.text` | 直訳調 | 任意 | Have the payment tool compare each payout with its invoice and reject any mismatch, so that an incorrect payout cannot be sent. | 決済ツールで各支払いを請求書と照合し、一致しないものをすべて受け付けない | 「決済ツールに各支払いを請求書と照合させ、一致しない支払いは一切受け付けさせない」 |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | `c.note` で、レポートの難しさが両方のプロンプトに共通して影響することを明示した。 |
| 2 | 案のとおり | `c.text` の、英文にない「今も」を削除した。a・b・d の「今も」は維持した。 |
| 3 | 案のとおり | 問題文と a〜d の `text` の全箇所を「カテゴリー」に統一した。ほかの欄には該当語なし。 |
| 4 | 案のとおり | 問題文、`b.text`、`b.note`、`c.text`、`d.text`、解説の全箇所を「エントリー」に統一した。 |
| 5 | 案のとおり | `d.note` を「エントリー」に直した。 |
| 6 | 案のとおり | 解説を「エントリー」に直した。 |
| 7 | 案のとおり | 問題文で、テストと分類器、採点役と分類器の並列関係が分かる形にした。 |
| 8 | 案のとおり | 問題文を「同じトレースを共有するスパンの組は1つもありません」に直した。 |
| 9 | 案のとおり | 問題文を「互いに時間が重なっているものは1組もありません」に直した。 |
| 10 | 案のとおり | 問いを「どの種類についてもグラフを正しくする変更はどれですか？」に直した。 |
| 11 | 案のとおり | `d.text` の「最終的な」を削除した。`d.note` と解説は変更なし。 |
| 12 | 別の訳 | 低スコアの事実を独立した文にし、続く文を「プロンプトでは、マニュアルに答えがないときはその旨を伝えるよう指示しているのに、Claude はそれでももっともらしい回答を書きます」とした。案の逆接を反映し、英文の still も明示した。 |
| 13 | 案のとおり | `c.text` に「アプリケーションが」を出し、呼び出す主体を明示した。 |
| 14 | 案のとおり | `b.text` の修飾関係を「サーバーのツールのうち、現時点で在庫を変更するものそれぞれに」に直した。 |
| 15 | 案のとおり | `d.note` を「正常に動作すると分かっているツール」に直した。 |
| 16 | 案のとおり | `d.text` を「各意図の会話のうち採点役が採点した件数で」に直した。 |
| 17 | 案のとおり | 問題文の2箇所を「ごく短時間で」「返しました」に直した。 |
| 18 | 案のとおり | `b.text` を「決済ツールに各支払いを請求書と照合させ、一致しない支払いは一切受け付けさせない」に直した。 |

- 開始時に未コミットの変更はなく、`app/ccdv-p-batches` の `815863ad` を取り込んで作業した。
- 対象13問・18項目を修正。全問の `ja.status` は `draft`。一覧外の問題や `ja` 以外の欄は変更していない。
- `./dev translate check docs/tasks/codex-269-ccdv-p-translate-gate3a-fix1.md`：13件を確認し、指摘なし。
- 選択肢の長さ（単一選択12問）：日本語÷英語の平均は正解0.541、誤り0.528、差+2.4%（目安±6%以内）。正解が最長の割合は日本語0/12、英語1/12、差-8ポイント（目安+15ポイント以内）。残した目安の外れなし。
- `./dev check`：成功（315テスト合格、データ検証・ビルド成功）。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：終了コード0、エラー0件、警告131件。警告に関係する計画や英文は今回の修正対象外のため変更していない。
- 差分を英文と再照合し、指示された欄の修正だけであることを確認。`git diff --check` も成功。

英文についての申し送り（英文は直さない）：

- なし
