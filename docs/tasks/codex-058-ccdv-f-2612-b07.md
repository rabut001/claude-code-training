# codex-058：CCDV-F 2612 の問題を作る（b07：スキル 1.3 の8問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

b07 は、スキル 1.3（Agent Pattern Diagnosis）の10問のうちの8問です。残りの2問（コンテキストの管理）は、差の方針 G-1.3-c がユーザーの決定待ちなので、あとのバッチで作ります。

1.3 は、うまく動かないエージェントのトレースや説明から、どの設計のパターン（ループの終わらせ方、サブエージェントの分離、記憶、コンテキストの管理）が欠けているかを見分けるスキルです。誤りの選択肢には、となりのパターンの直し方を入れてあります。

b05 と b06 のレビューでは、選択肢だけを見ても全問の正解が当たりました。誤りにした「原則の選択肢」が、正解ほど教科書どおりに見えなかったためです。そこで b07 では、**正解のほうが教科書から一歩外れて見える**問題を2問入れました。

- 5：教科書どおりに見える「再開（resume）で会話を丸ごと戻す」が誤りで、「新しいセッションを始めて、外に書いた進み具合を読む」が正解。問題文の事実（コンテナが夜のうちに入れ替わる、決めたことが失われる）で決まります。
- 7：教科書どおりに見える「サブエージェントは要約した結果を返す」が誤りで、「表を共有の保存場所に書き、参照だけを返す」が正解。問題文の事実（顧客は正確な数値を必要とする）で決まります。

この2問では、誤りの選択肢（5 の再開、7 の要約）を、正解と同じ程度にもっともらしく、原則に沿った言い方で書いてください。正解の選択肢にだけ根拠（「so that 〜」など）を付けないでください。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-1.3-001` | `plan/d1/ccdvf2612-og-1.3-001.json` | `knowledge-assistant` | `usage-data` | `symptom` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-1.3-002` | `plan/d1/ccdvf2612-og-1.3-002.json` | `ci-automation` | `error-log` | `symptom` | 2 | `most-effective` |
| 3 | `ccdvf2612-og-1.3-003` | `plan/d1/ccdvf2612-og-1.3-003.json` | `fintech-ops` | `trace` | `symptom` | 2 | `root-cause` |
| 4 | `ccdvf2612-og-1.3-004` | `plan/d1/ccdvf2612-og-1.3-004.json` | `health-notes` | `prompt` | `knowledge` | 2 | `root-cause` |
| 5 | `ccdvf2612-og-1.3-005` | `plan/d1/ccdvf2612-og-1.3-005.json` | `data-pipeline` | `config` | `tradeoff` | 3 | `most-effective` |
| 6 | `ccdvf2612-og-1.3-006` | `plan/d1/ccdvf2612-og-1.3-006.json` | `saas-feature` | `error-log` | `symptom` | 2 | `most-effective` |
| 7 | `ccdvf2612-og-1.3-007` | `plan/d1/ccdvf2612-og-1.3-007.json` | `doc-review` | `trace` | `tradeoff` | 3 | `most-effective` |
| 8 | `ccdvf2612-og-1.3-008` | `plan/d1/ccdvf2612-og-1.3-008.json` | `ops-agent` | `trace` | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccdv-f-2612/d1/`。どれも1つ選ぶ問題で、`subdomain` は `1.3 Agent Pattern Diagnosis` です（`plan/targets.json` の名前）。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/1.3.md`
- 正解の位置（a〜d）は、8問で偏らないようにします。
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 選択肢は、パターンの呼び名（「ループの終わらせ方」「サブエージェントの分離」など）だけで書かず、具体的な変更を書きます（差の方針 G-1.3-a）。
  - 記事の数値（サブエージェントの数、ツール呼び出しの回数、トークン数など）やファイル名（`claude-progress.txt`、`init.sh` など）は書きません。問題文の数値は、計画にある、その会社のデータだけです（G-1.3-g）。
  - 圧縮（compaction）やサブタイプに頼る問題では、それをトレースやログとして問題文に示します（G-1.3-e・f）。
  - 4 のサブエージェントは fork ではないことを、問題文に書きます（G-1.3-h）。
  - 6 は、ツールの説明文の書き直しを問う問題にしません（それは 8.1 の範囲です）。手書きのループで上限がない 1.2-007 とも違い、SDK の上限はあってそこに達している、という形です。
  - 8 は、2.2-009（決まった規則が圧縮で消える→CLAUDE.md）と違い、実行ごとに変わる計画と進み具合です。規則のファイルに入れる選択肢は誤りです。
  - `symptom` の問題（1・2・3・6・8）は、原因を問題文に書きません。

## 作業メモ（Codex が書く）
