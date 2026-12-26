# codex-266：Claude Certified Developer – Professional の和訳を直す（pilot の作り直した7問、1回目）

- 状態：未着手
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
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |

英文についての申し送り（英文は直さない）：

- なし
