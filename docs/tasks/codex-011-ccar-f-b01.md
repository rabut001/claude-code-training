# codex-011：CCAR-F の問題を作る（b01：TS 1.2・1.3 の残り4問）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`（この指示書の「最初の1回だけ」で作る）
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」

## 背景

試作（通し運転と試作2）が終わり、残りの問題を TS ごとのバッチで作ります（`docs/ccar-f/batches.md`）。
これが最初のバッチで、量産の流れ（Claude が `./dev codex` で Codex を起動し、1問ずつコミットする）を確かめる試しも兼ねています。**流れの中で困ったこと**（手順の分かりにくさ、実行制限で失敗したコマンドなど）も、作業メモに書いてください。

これまでとの違い：

- ブランチは、バッチごとに作らず `content/ccar-f-author` を続けて使います。各バッチの最初に `app/ccar-f-batches` を取り込みます。
- **1問できるたびに、その1問だけをコミット**します。途中で止まっても、次の実行でコミット済みの問題を飛ばして続けられるようにするためです。

## 最初の1回だけ

試作の12問を集めた `content/ccar-f-author` を作ります。

```bash
cd ~/repos/claude-code-training.codex
git status                                   # 変更が残っていないこと
git switch -c content/ccar-f-author content/ccar-f-pilot2
git merge --no-edit content/ccar-f-pilot     # 通し運転の6問を足す（ぶつからないことを確認済み）
```

すでに `content/ccar-f-author` があり、そこにいるなら、この節は飛ばします。そのあと、手順の「3」（`git merge --no-edit app/ccar-f-batches`）から続けます。

## やること

| 順 | 問題ID | 計画 | シナリオ | 型 | 難しさ | 問い方 |
|---|---|---|---|---|---|---|
| 1 | `ccarf-og-1.2-006` | `plan/s3.json` | S3 | `symptom` | 3 | `most-effective` |
| 2 | `ccarf-og-1.2-007` | `plan/s3.json` | S3 | `tradeoff` | 2 | `best-approach` |
| 3 | `ccarf-og-1.3-006` | `plan/s4.json` | S4 | `knowledge` | 2 | `best-approach` |
| 4 | `ccarf-og-1.3-007` | `plan/s4.json` | S4 | `symptom` | 2 | `most-effective` |

- 置き場所：`data/questions/ccar-f/d1/`。どれも1つ選ぶ問題です。
- 材料：計画と、まとめ資料（`notes/00-exam.md`、`notes/d1.md` の 1.2・1.3）。
- このバッチで特に気をつけること：
  - 3・4 は、初めての **S4**（Developer Productivity with Claude）の問題です。設定は `notes/00-exam.md` の「2」に足しました。Agent SDK で作った開発者向けのツールで、問題文では "your tool" "the tool" と書けます。
  - 1（`symptom`）は、コーディネーターのアウトラインやサブトピックの一覧を問題文に出しません。「アウトラインが狭い」とも書きません（計画の `situation` と `avoid`）。
  - 3（`knowledge`）は、問題文に fork・branch・copy という言葉を使いません。選択肢の名前（`fork_session=True`、`enable_file_checkpointing=True`、`rewind_files()`）は計画のとおりに書きます。
  - 4（`symptom`）は、`tools` と `disallowedTools` を選択肢の外に出しません。`allowedTools` はどこにも出しません（G-1.3-b）。

## 作業メモ（Codex が書く）

| 順 | 問題ID | 状態 | メモ（計画からの変更、残った警告とその理由、申し送り） |
|---|---|---|---|
| 1 | `ccarf-og-1.2-006` | | |
| 2 | `ccarf-og-1.2-007` | | |
| 3 | `ccarf-og-1.3-006` | | |
| 4 | `ccarf-og-1.3-007` | | |

### 流れについて

- 困ったこと・分かりにくかったこと：
