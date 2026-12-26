# codex-266：Claude Certified Developer – Professional の和訳を直す（pilot の作り直した7問、1回目）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`5eef5d70dd5066fc9001a737a2c6a28b24605a37`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccdv-p/d2/ccdvp-og-2.1-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.1-003.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.2-002.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-002.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvp-og-2.4-001` | `c.text` | 直訳調（かかり先） | 要修正 | each statement is based on the passages it received | 各記述が受け取った一節に基づくように、Claude に回答の前に根拠となる一節を引用させる | 回答の各記述が Claude の受け取った一節に基づくように、回答の前に根拠となる一節を引用させる |
| 2 | `ccdvp-og-2.4-001` | `explanation` | 訳語（衝突） | 要修正 | Repair the retrieval stage that loses the evidence: search decides … | 検索の過程で根拠が失われる段階を修正します。検索はどの一節が… | 取得の過程のうち、根拠が失われている段階を修正します。検索はどの一節が見つかるかを決め、…（*retrieval* は全体、*search* はその中の1段階） |
| 3 | `ccdvp-og-2.2-002` | `explanation` | 直訳調 | 任意 | matches the work in progress to the slowest limit; a queue can then hold the excess, as long as the peak ends | 実行中の処理量を最も処理速度を制約する制限に合わせます。ピークが終わるのであれば、その間、キューに超過分を保持できます | バックプレッシャーは、実行中の処理量を、処理速度を最も強く制約している制限に合わせます。そうすれば、ピークがいずれ終わる限り、超過分をキューに保持できます |
| 4 | `ccdvp-og-2.1-003` | `explanation` | 直訳調 | 任意 | or hold back work that can wait | 待てる処理を控えます | 後回しにできる処理の実行を遅らせます（「控える」は「実行しない」とも読める） |
| 5 | `ccdvp-og-2.1-003` | `d.text` | 直訳調 | 任意 | cannot use up the assistants' share of the limit | アシスタントの制限の取り分を使い尽くせないように | 制限のうちアシスタントの取り分を使い尽くせないように |
| 6 | `ccdvp-og-2.1-001` | `question` | 訳語（不統一） | 任意 | the same model on a second platform | 別のプラットフォーム上の同じモデルに切り替えます | 2つ目のプラットフォーム上の同じモデルに切り替えます（選択肢の「2つ目のプラットフォーム」とそろえる） |
| 7 | `ccdvp-og-2.2-001` | `question` | 直訳調 | 任意 | A service writes long reports through the Claude API while users wait. | あるサービスは、ユーザーを待たせながら Claude API を通じて長いレポートを作成しています。 | あるサービスは、Claude API を通じて長いレポートを作成しており、その間、ユーザーは完成を待っています。 |
| 8 | `ccdvp-og-2.4-002` | `question` | 直訳調 | 任意 | Users prefer complete answers to quick ones. Which change best provides complete answers? | 必要な情報がすべて揃った回答（2か所） | 「漏れのない回答」に2か所ともそろえる（長い言い回しが続いて読みにくい） |

## 作業メモ（Codex が書く）

| # | 結果（案のとおり／別の訳／直さない） | 理由、合わせて直した欄 |
|---|---|---|
| 1 | 案のとおり | 一節を受け取る主体が Claude であることを明示し、「各記述」が受け取るという読みを解消した。 |
| 2 | 案のとおり | 根拠を取得する過程全体と、その中で一節を見つける検索の段階を区別した。用語集に search と区別する場合の retrieval（取得）を追記した。 |
| 3 | 案のとおり | 何が処理速度を制約するのかを読み取りやすくし、キューに超過分を保持できる条件も英文に合わせて明示した。 |
| 4 | 案のとおり | 「控える」を「後回しにできる処理の実行を遅らせる」に変え、実行を取りやめるという読みを避けた。 |
| 5 | 案のとおり | 「制限のうちアシスタントの取り分」とし、何の取り分かを読み取りやすくした。 |
| 6 | 案のとおり | 問題文の second platform を「2つ目のプラットフォーム」とし、選択肢とそろえた。 |
| 7 | 案のとおり | サービスが作成している間にユーザーが待っているという関係を、2つの節に分けて示した。 |
| 8 | 案のとおり | 問題文の complete answers の2か所を「漏れのない回答」にそろえた。 |

- 対象6問の8項目を修正した。全問 `ja.status` は `draft`。同じ問題のほかの欄に用語を合わせる追加修正は不要だった。
- 開始時に未コミットの変更はなく、`app/ccdv-p-batches` を `33f4aeea` まで取り込んで着手した。判断に迷って残した訳はない。
- `./dev translate check docs/tasks/codex-266-ccdv-p-translate-pilot2-fix1.md`：6問を確認し、指摘なし。1つ選ぶ5問の日本語÷英語の平均は正解0.488・誤り0.492（差-0.9%、目安±6%）。正解が最長の割合は日本語1/5・英語3/5（-40ポイント、目安+15まで）。10問未満なので参考値。残した目安の外れはない。
- `./dev check`：310テスト成功、データ検証・ビルド成功。警告1件は作成中の CCDV-P が予定180問に対して7問であること。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件・警告4件。通常表示でも確認し、公式サンプルの `.cache/ccdv-p/sources/S01.txt` がなく言い回しの重なりを確認できないことと、英文の問題文が100語の3問（2.1-003、2.2-001、2.4-002。上限100語内）が原因だった。
- 差分を読み直し、問題データは指定された `ja` の欄だけが変わっていることを確認した。`git diff --check` も成功した。

英文についての申し送り（英文は直さない）：

- なし
