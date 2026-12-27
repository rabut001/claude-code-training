# codex-276：Claude Certified Developer – Professional の和訳を直す（h11、1回目）

- 状態：未着手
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
