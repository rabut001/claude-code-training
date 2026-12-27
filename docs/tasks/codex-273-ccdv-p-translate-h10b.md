# codex-273：Claude Certified Developer – Professional の和訳（h10 の残り2問と、軽い直し2か所）

- 状態：完了
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」）
- 試験ID：`ccdv-p`
- ブランチ：`content/ccdv-p-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 取り込むブランチ：`app/ccdv-p-batches`
- 渡したときのコミット：`8484b0719c8aafca35144204e51f70bd5a2b8b82`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。上から順に訳す。

```text
data/questions/ccdv-p/d6/ccdvp-og-6.1-003.json
data/questions/ccdv-p/d8/ccdvp-og-8.2-004.json
data/questions/ccdv-p/d4/ccdvp-og-4.2-005.json
data/questions/ccdv-p/d2/ccdvp-og-2.4-001.json
```

## この回だけのこと

- バッチの分け方（コミットの単位）：1つ（h10-2）
- 6.1-003 と 8.2-004 は、同じ問題ID で、いちから作り直した。前の訳は使わず、全部の欄を訳す
- **4.2-005 と 2.4-001 は、訳し直さない。** 次の1か所ずつだけを直す（案。英文と合わなければ、合う訳にして理由を書く）

| 問題ID | 欄 | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|
| `ccdvp-og-4.2-005` | `question` | so buyers receive text messages that nobody asked for | 購入者にだれも頼んでいないテキストメッセージが届いています | だれも頼んでいないテキストメッセージが購入者に届いています（「購入者に頼んでいない」と読みかけるため） |
| `ccdvp-og-2.4-001` | `c.text` | check each claim in its answer against the chunks it received | 回答内の各主張を受け取ったチャンクと照合させる | 回答内の各主張を、受け取ったチャンクと照合させる（読点を足すだけ） |

- 気をつけること：問題ごとの訳し方は `docs/ccdv-p/review/translation-notes.md`

## 作業メモ（Codex が書く）

| バッチ | 状態 | 問題数 | 選択肢の比（正解／誤り） | 正解がいちばん長い（日本語／英語） | メモ（足した訳語、目安の外れと理由、迷った訳） |
|---|---|---|---|---|---|
| h10-2 | 完了 | 4問（全欄和訳2問・指定箇所の修正2問） | 0.567／0.548（差 +3.4%） | 0／4（0%）／0／4（0%） | 目安の外れなし（4問なので参考）。訳語に coding agent＝コーディングエージェント、caller＝呼び出し側、effort sweep＝effort の設定を一通り試すことを追加。6.1-003 の route は問題別の申し送りに従い「ルーティングする」とした。4.2-005 と 2.4-001 は指示案どおりの1か所ずつだけを修正。全4問の ja.status は draft。 |

- `./dev translate check docs/tasks/codex-273-ccdv-p-translate-h10b.md`：指摘なし。選択肢を英文と照合し、同じ密度・文型で訳していることを確認した。
- `./dev check`：315テスト、データ検証、ビルドがすべて成功。
- `./dev py tools/check_ccar_f.py --exam ccdv-p -q`：エラー0件、警告128件。
- 問題データは一覧の4ファイルの `ja` だけを変更。英文と `supplement` は変更していない。

英文についての申し送り（英文は直さない）：

- なし
