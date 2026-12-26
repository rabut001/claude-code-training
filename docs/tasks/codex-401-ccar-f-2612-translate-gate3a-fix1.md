# codex-401：Claude Certified Architect – Foundations（v1.2）の和訳を直す（関門③の1回目の2問、1回目）

- 状態：未着手
- 担当：Codex
- 手順：スキル `author-translate`（`docs/authoring/translation.md` の「7」の「直しの指示書のとき」）
- 試験ID：`ccar-f-2612`
- ブランチ：`content/ccar-f-2612-translate`
- 作業フォルダ：`~/repos/claude-code-training.codex-ccar-f-2612`
- 取り込むブランチ：`app/ccar-f-2612-batches`
- 渡したときのコミット：`406bdd536c48cd1c878fcbdb687eda6f5b153021`
- 最初の1回だけ：なし

## 渡すファイル

この一覧の `ja` だけを書く。

```text
data/questions/ccar-f-2612/d3/ccarf2612-og-3.1-008.json
data/questions/ccar-f-2612/d3/ccarf2612-og-3.3-004.json
```

## 直す所

「直し方の案」は案。英文と合わなければ、英文に合う訳にして、作業メモに理由を書く。種類が「英文の変更」の行は、その欄の全部を訳し直す。

| # | 問題ID | 欄 | 種類 | 重さ | 英文 | 今の訳 | 直し方の案 |
|---|---|---|---|---|---|---|---|
| 1 | `ccarf2612-og-3.3-004` | `d.text` | ヒント | 要修正 | Reject it: keep the 25 lines in the root `CLAUDE.md`, because they are meant for all the code, not for one part of it. | 「提案を採用せず、25行をルートの `CLAUDE.md` に残す。コードの一部ではなく、すべてに適用する規約だからである」 | 「提案を採用しない。25行はルートの `CLAUDE.md` に残す。コードの一部ではなく、すべてのコードに適用する規約だからである」（コロンの a と d を同じ形にする。「すべて」が何のすべてかも書く） |
| 2 | `ccarf2612-og-3.3-004` | `c.text` | ヒント | 要修正 | because conventions are easier to maintain in one file | 「…まとめたほうが保守しやすいためである」 | 「…まとめたほうが保守しやすいからである」（d の *because* と同じ結びにする） |
| 3 | `ccarf2612-og-3.3-004` | `explanation` | 誤訳 | 要修正 | conventions that concern only some files | 「一部のファイルに関わる規約」 | 「一部のファイルだけに関わる規約」（*only* を落とさない） |
| 4 | `ccarf2612-og-3.3-004` | `d.note` | 訳語 | 任意 | which loads in every session | 「毎回のセッションで読み込まれる」 | 「すべてのセッションで読み込まれる」（c.note の *Every session* とそろえる） |
| 5 | `ccarf2612-og-3.3-004` | `question` | 直訳調 | 任意 | 25 lines on naming and error handling for all the code in … / 45 lines on Storybook for the `*.stories.tsx` files … | 「すべてのコードに適用する命名とエラー処理に関する25行」「ファイルに適用するStorybookに関する45行」 | 「すべてのコードに適用する、命名とエラー処理に関する25行」「ファイルに適用する、Storybookに関する45行」 |
| 6 | `ccarf2612-og-3.1-008` | `question` | 直訳調 | 任意 | First, a generator turns … / Second, the team prefers small functions … | 「まず、APIスキーマファイルから…」「次に、チームは…」 | 「1つ目は、…」「2つ目は、…」のように、2つの決まりを数えていると分かる形にする（手順の順番に読めるため） |
| 7 | `ccarf2612-og-3.1-008` | `b.note` | 誤訳 | 任意 | but nothing makes it run after a schema edit | 「スキーマの編集後に実行させる仕組みはありません」 | 「…確認なしで実行できますが、それだけでは、スキーマの編集後に実行されるようにはなりません」（Claude Code にその仕組みがない、と読めないようにする） |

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

英文についての申し送り（英文は直さない）：

- なし
