# codex-050：CCDV-F 2612 の問題を作る（試作：スキル 2.1・2.4 を3問ずつ）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccdv-f-2612-author`（ユーザーが `main` から作成する。Codex の実行ルールでは新しいブランチを作れないため）
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」
- 前提：今いるブランチが `content/ccdv-f-2612-author` で、未コミットの変更がないこと（前回の実行が作業メモに再開位置を書いた変更は除く）。満たしていなければ、何も変えずに止めて、作業メモにそう書く

## 背景

CCDV-F の新しい版（2026/12/07 以降。試験ID `ccdv-f-2612`、問題IDの頭は `ccdvf2612`）の問題を、CCAR-F と同じやり方で自作します（`AGENTS.md` の「3-1」、`docs/tasks/claude-003-ccdv-f-2612-roadmap.md`）。
これはその最初の試作です。作問ガイド（`docs/ccdv-f-2612/authoring-guide.md`、ユーザーが承認済み）が、この試験でも伝わるかを確かめます。**書きにくかった点、ガイドや計画の分かりにくかった点の報告**も大事な成果です（「作業メモ」）。

CCAR-F との違い（くわしくは作問ガイド）：

- **シナリオがありません。** 問題文は1問で完結させ、最初の文で、だれが何を作っているかを書きます。問題ファイルに `scenario` を書きません。
- 計画に **現場**（`setting`）と**材料**（`material`）があります。現場は具体的なシステムとして書き（一覧の ID や説明文は書かない）、材料は問題文の中で引用するか要約して見せます。どちらも問題ファイルには入れません。
- 今の版のサンプル問題は、選択肢が「やり方＋"so that ..."（そのねらい）」の形です。この形を使ってかまいません。
- 確認ツールは `--exam ccdv-f-2612` を付けて動かします。

## 始めかた

`docs/ccdv-f-2612/batches.md` の「3. Codex の手順」のとおりです。要点だけ書きます。

```bash
cd ~/repos/claude-code-training.codex
git status --short
git branch --show-current                        # content/ccdv-f-2612-author であること
git merge --no-edit app/ccdv-f-2612-batches      # 作問ガイド・計画・まとめ資料・確認ツール・この指示書を取り込む
```

- `.cache/ccdv-f-2612/sources/S01.txt` がなければ、`./dev py tools/fetch_sources.py --exam ccdv-f-2612 S01` で取得します（公式サンプルとの言い回しの重なりを確かめるため）。
- ほかの `app/*` のブランチは取り込みません。

## やること

| 順 | 問題ID | 計画 | 現場 | 材料 | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|---|
| 1 | `ccdvf2612-og-2.1-001` | `plan/d2/ccdvf2612-og-2.1-001.json` | `fintech-ops` | `request` | `direct` | 2 | `most-effective` |
| 2 | `ccdvf2612-og-2.1-002` | `plan/d2/ccdvf2612-og-2.1-002.json` | `data-pipeline` | `code` | `knowledge` | 2 | `most-effective` |
| 3 | `ccdvf2612-og-2.1-003` | `plan/d2/ccdvf2612-og-2.1-003.json` | `saas-feature` | `requirement` | `tradeoff` | 2 | `best-approach` |
| 4 | `ccdvf2612-og-2.4-001` | `plan/d2/ccdvf2612-og-2.4-001.json` | `knowledge-assistant` | `usage-data` | `symptom` | 3 | `most-effective` |
| 5 | `ccdvf2612-og-2.4-002` | `plan/d2/ccdvf2612-og-2.4-002.json` | `doc-review` | `error-log` | `symptom` | 2 | `most-effective` |
| 6 | `ccdvf2612-og-2.4-003` | `plan/d2/ccdvf2612-og-2.4-003.json` | `health-notes` | `error-log` | `knowledge` | 2 | `most-effective` |

- 置き場所：`data/questions/ccdv-f-2612/d2/`。どれも1つ選ぶ問題です。
- `subdomain` は、1〜3 が `2.1 Messages API Mechanics`、4〜6 が `2.4 Integration Resilience` です。
- 材料：表の計画、`docs/ccdv-f-2612/authoring-guide.md`、`docs/ccdv-f-2612/notes/00-exam.md`、`docs/ccdv-f-2612/notes/ts/2.1.md`、`docs/ccdv-f-2612/notes/ts/2.4.md`
- 1問できるたびに、次を1行ずつ実行してから、その1問だけをコミットします。

  ```bash
  ./dev validate
  ./dev py tools/check_ccar_f.py --exam ccdv-f-2612
  ./dev check
  ```

- このバッチで特に気をつけること：
  - 4・5（`symptom`）は、原因を問題文に書きません。4 は「ramp」「burst」、エラーコード、エラーメッセージの文を書かない。5 は `stop_reason`、refusal、declined、safety を書かない（計画の `avoid`）。
  - 2 と 6 の知識の誤りの名前（`request_index`、`files-api-2025-04-14`）は、計画のとおりに書きます。ほかの名前を新しく作りません。
  - 3（`tradeoff`）は、ボタンとダイジェストの時間の事実を書くだけにして、「どちらが待てるか」は書きません。数値（70%、半額、3分の1）は計画のとおりにします。
  - API のエラーメッセージの文を引用しません（1・4・6）。ステータスと `error.type`（`invalid_request_error` など）だけを書きます。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccdvf2612-og-2.1-001` | | |
| 2 | `ccdvf2612-og-2.1-002` | | |
| 3 | `ccdvf2612-og-2.1-003` | | |
| 4 | `ccdvf2612-og-2.4-001` | | |
| 5 | `ccdvf2612-og-2.4-002` | | |
| 6 | `ccdvf2612-og-2.4-003` | | |

### 書きにくかった点、分かりにくかった点

（シナリオがないこと、現場と材料の扱い、作問ガイドや計画で迷ったところを書く）
