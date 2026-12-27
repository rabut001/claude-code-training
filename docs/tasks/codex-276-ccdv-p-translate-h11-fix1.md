# codex-276：Claude Certified Developer – Professional の和訳を直す（h11、1回目）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`bc30baea8373017713ea37f768609a6bbcd8f506`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d1/ccdvp-og-1.1-003.json
data/questions/ccdv-p/d1/ccdvp-og-1.3-007.json
data/questions/ccdv-p/d1/ccdvp-og-1.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-008.json
data/questions/ccdv-p/d4/ccdvp-og-4.1-009.json
data/questions/ccdv-p/d5/ccdvp-og-5.3-007.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-1.3-007` | `explanation` | 誤訳 | 要修正 | parts of a loop encode assumptions about a model that go stale | ループの一部には、やがて古くなるモデルについての前提が組み込まれているためです。 | 「ループの一部には、モデルについての前提が組み込まれており、その前提はやがて古くなるためです。」（古くなるのは前提） |
| 2 | `ccdvp-og-1.3-007` | `b.text`、`b.note` | 訳語 | 要修正 | publish it in versions, so that each service can pin the version ／ Pinning controls | テストした版を固定できるように、…版を付けて公開する ／ 版の固定で | 「テストしたバージョンを固定できるように、1つのループを標準とし、バージョンを付けて公開する」／「バージョンの固定で」（用語集。申し送りも直した） |
| 3 | `ccdvp-og-5.3-007` | `a.text`、`c.text`、`d.text` | 直訳調 | 要修正 | to the old or the redesigned page | 古いページとデザインを変更したページにユーザーを無作為に割り当て | c「古いページか、デザインを変更したページに、ユーザーを無作為に割り当て」。形をそろえ、d「古いプロンプトか、新しいプロンプトに、…」、a「その週より前のサービスか、現在のサービスに、…」（「古い…と新しい…」が1つに読めるため） |
| 4 | `ccdvp-og-1.1-003` | `question` | 直訳調 | 任意 | which nearly fill its context window | ログはコンテキストウィンドウのほぼ全体を占めます。 | 「ログは、そのサブエージェントのコンテキストウィンドウのほぼ全体を占めます。」 |
| 5 | `ccdvp-og-1.1-003` | `b.text` | 文体 | 任意 | reads each component's logs in turn and weighs | 各コンポーネントのログを順番に読み、すべての根拠を1つのコンテキストで検討させる | 「…ログを順番に読ませ、…検討させる」 |
| 6 | `ccdvp-og-1.3-007` | `a.note` | 直訳調 | 任意 | let a fix be made once | 修正は1回で済み | 「修正を1回で行え、」 |
| 7 | `ccdvp-og-1.4-001` | `b.note` | 直訳調 | 任意 | Agent B's steady growth comes from dialogue | エージェント B の着実な増加は対話によるもので | 「エージェント B の入力トークン数が少しずつ増え続けるのは対話によるもので」 |
| 8 | `ccdvp-og-2.4-008` | `question` | 直訳調 | 任意 | Wrong answers repeat the right part's record exactly | そのまま繰り返しています | 「そのまま返しています」 |
| 9 | `ccdvp-og-2.4-008` | `c.text` | 訳語 | 任意 | Retrieve more candidates | 検索する候補を増やし | 「取得する候補を増やし」 |
| 10 | `ccdvp-og-4.1-009` | 全部の欄 | 訳語 | 任意 | the right passage | 正しい箇所 | 「正しい一節」（用語集。その問題の全部の欄で） |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | `explanation` で、やがて古くなるのはモデルについての前提だと明示した。 |
| 2 | 案のとおり | `b.text` の2か所と `b.note` の「版」を、用語集どおり「バージョン」にそろえた。 |
| 3 | 案のとおり | `a.text`・`c.text`・`d.text` を「…か、…に、ユーザーを無作為に割り当て」にそろえた。 |
| 4 | 案のとおり | `question` で、コンテキストウィンドウがそのサブエージェントのものだと明示した。 |
| 5 | 案のとおり | `b.text` を「ログを順番に読ませ」にし、後ろの「検討させる」とそろえた。 |
| 6 | 案のとおり | `a.note` を「修正を1回で行え」にした。 |
| 7 | 案のとおり | `b.note` で、増えるものが入力トークン数だと明示し、「少しずつ増え続ける」にした。 |
| 8 | 案のとおり | `question` を「そのまま返しています」にした。値が古いという説明は加えていない。 |
| 9 | 案のとおり | `c.text` を「取得する候補を増やし」にした。 |
| 10 | 案のとおり | `question`、`a.text`、`b.text`、`c.text`、`c.note` の「正しい箇所」を「正しい一節」にした。同じものを指す `a.text` の「その箇所」と `b.note` の「検索で返された箇所」も「一節」にそろえた。 |

- 着手時、`content/ccdv-p-translate` に未コミットの変更はなく、前回分として再開する変更・作業メモもなかった。指定の `app/ccdv-p-batches` を `29c6b7e8` まで取り込んだ。
- 6問・10項目（任意の項目を含む）を修正した。6問の `ja.status` はいずれも `draft`。問題データは `ja` だけを変更し、英文・正解・補足は変更していない。新しい訳語はなく、用語集への追記はない。
- `./dev translate check docs/tasks/codex-276-ccdv-p-translate-h11-fix1.md`：指摘なし。6問なので長さの集計は参考値。日本語÷英語の平均は正解 0.496、誤り 0.476、差 +4.2%（目安±6%以内）。正解が最長の割合は日本語・英語とも3/6、増加0ポイント（目安+15以内）。残した目安の外れはない。
- `./dev check`：315テスト、データ検証、ビルドがすべて成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、警告138件。警告は残るが、この指示書の修正範囲を広げる変更はしていない。
- 英文についての新たな申し送り、判断を保留した項目はない。
