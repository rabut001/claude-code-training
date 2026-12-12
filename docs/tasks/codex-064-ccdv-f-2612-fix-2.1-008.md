# codex-064：CCDV-F 2612 の問題を直す（2.1-008、差の方針 G-2.1-e）

- 状態：完了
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

- 前提確認：`content/ccdv-f-2612-author` で未コミットの変更なし。`main` は取り込み済み。最初に `app/ccdv-f-2612-batches` を取り込んだ。
- 修正：`ccdvf2612-og-2.1-008` の1問。thinking の設定を述べた文を削除し、計画の順番どおり「The model and settings the agent uses support forced tool choice.」を入れた。解説も、このエージェントの対応する構成を前提に、最初のツールを強制して以後は既定に戻す説明にした。
- 正解・選択肢・各 `note` は G-2.1-e に抵触しないため維持。問題 ID と `ja.status: todo` も維持した。
- 問題だけのコミット：`c06f289`（CCDV-F 2612：ccdvf2612-og-2.1-008 を G-2.1-e に合わせて修正）。
- 検証：`./dev validate`、`./dev py tools/check_ccar_f.py --exam ccdv-f-2612`、`./dev check` が成功。テスト116件成功、計画の検査はエラー0件。公式サンプルのキャッシュ `S01.txt` は取得済みで、言い回しの重複の警告なし。
- 残った警告：量産途中の問題数81/180問、および対象外の `ccdvf2612-og-2.4-001`（106語）と `ccdvf2612-og-2.4-006`（103語）の長さの警告。今回の対象には警告なし。
- 申し送り：計画からの変更・判断に迷った点なし。修正によって問題の sha256 が変わるので、G-2.1-e に沿った再レビューをお願いします。push はしていない。
