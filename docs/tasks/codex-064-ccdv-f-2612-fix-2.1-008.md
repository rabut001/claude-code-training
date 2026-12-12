# codex-064：CCDV-F 2612 の問題を直す（2.1-008、差の方針 G-2.1-e）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

いまのドキュメントでは、`tool_choice` でツールの呼び出しを強制する方法（`any`、名前を指定した `tool`）が、最新のいくつかのモデルと manual extended thinking では 400 エラーになります。ユーザーはこの差の方針を G-2.1-e として決めました（CCAR-F の G-2.3-g と同じ方針）。

- 強制を正解にしてよい。
- 問題文にモデル名も thinking の設定も書かない。代わりに「このアプリが使うモデルと設定は、ツールの強制に対応している」と1文で書く。
- strict tool use などの代わりの案や、「強制はエラーになる」で誤りになる選択肢は作らない。
- 解説では、どのモデルでも強制を受け付けるとは書かない。

合格済みの 2.1-008 は問題文に「レイテンシを抑えるため thinking を切っている」と書いていたので、判定を `fix` に戻し、計画を直しました（`app/ccdv-f-2612-batches` の最新）。

## やること

| 順 | 問題ID | 計画 | すること |
|---|---|---|---|
| 1 | `ccdvf2612-og-2.1-008` | `plan/d2/ccdvf2612-og-2.1-008.json` | 問題文と解説を G-2.1-e に合わせて直す |

- 最初に `app/ccdv-f-2612-batches` を取り込みます。
- 問題文から thinking の設定の文を消し、「The model and settings the agent uses support forced tool choice.」と同じ意味の1文を入れます（計画の `situation` の順番）。モデル名は書きません。
- 正解（名前を指定した `tool` で `get_change_window` を最初に呼ばせ、そのあとは既定に戻す）と誤りの選択肢は、そのままでかまいません。直すときは、どれも G-2.1-e に合うようにします。
- 解説と選択肢の `note` に「どのモデルでも受け付ける」「thinking を切っているので使える」と読める言い方があれば直します。
- 問題 ID は変えません。`ja` は `todo` のままです。
- 直したら、次を1行ずつ実行してから、この1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

## 作業メモ（Codex が書く）
