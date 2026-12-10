# codex-047：CCAR-F 4.3-006・4.4-001・4.4-002・5.3-003 を直す（作風の確認の指摘、2回目）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」（取り込み・確認・コミット）
- 前提：codex-046 が完了していること（5.6-001〜004 がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 背景

ユーザーの作風の確認（2回目）で、4問が ng になりました（`docs/ccar-f/review/style-check.md` の 2026-12-10 の行）。どれも**問題文だけ**の指摘で、選択肢・`note`・`explanation`・正解は「このままでよい」とされています。計画（`docs/ccar-f/plan/`）の `situation` も、これに合わせて直してあります。

ユーザーが文面まで示しているところは、**その文面をそのまま使います**。

## やること

1問ごとに1回コミットします（順番どおり）。

| 順 | 問題ID | ファイル | コミットのメッセージ |
|---|---|---|---|
| 1 | `ccarf-og-4.3-006` | `data/questions/ccar-f/d4/ccarf-og-4.3-006.json` | `CCAR-F b20：ccarf-og-4.3-006 を直す（作風の確認の指摘）` |
| 2 | `ccarf-og-4.4-001` | `data/questions/ccar-f/d4/ccarf-og-4.4-001.json` | `CCAR-F b21：ccarf-og-4.4-001 を直す（作風の確認の指摘）` |
| 3 | `ccarf-og-4.4-002` | `data/questions/ccar-f/d4/ccarf-og-4.4-002.json` | `CCAR-F b21：ccarf-og-4.4-002 を直す（作風の確認の指摘）` |
| 4 | `ccarf-og-5.3-003` | `data/questions/ccar-f/d5/ccarf-og-5.3-003.json` | `CCAR-F b26：ccarf-og-5.3-003 を直す（作風の確認の指摘）` |

### 1. 4.3-006

`en.question` の1文目を、次の文にします（ほかの文は変えません）。

> Claude extracts only `invoice_date`, `amount`, and `currency` from each invoice; every record passes schema validation.

ユーザーの指摘：いまの "The invoice path extracts" では、読み取りが LLM の作業だとわからず、ツールやスクリプトで対応する案（b）のほうが妥当に見える。

### 2. 4.4-001

`en.question` の次の文を、

> A sample spans many constructs; varying messages prevent grouping category/message/outcome records by trigger.

次の文に差し替えます（ほかの文は変えません）。

> Sampled dismissals span many constructs, and varying messages prevent grouping them by what triggered them.

### 3. 4.4-002

`en.question` 全体を、ユーザーの案（91語）にします。

> The review step runs `claude -p` with the team's review prompt and returns structured findings (file, line, severity, message) that the pipeline's script posts as inline comments. Before posting, the script rejects findings whose line is outside the pull request's changed hunks. About 6% are rejected, such as line 212 of `src/auth/session.py`, whose changes span lines 40–75. Most describe real problems but cite the wrong line, sometimes in another hunk. Rerunning the whole review gave similar rejection rates. What should the team do with the rejected findings?

- 問いの文が "the findings that fail the check" から "the rejected findings" に変わります。選択肢・`note` の "fail the check"、"posting check" はそのままでかまいません（ユーザーは「選択肢・note・解説はこのままでよい」としています）。

### 4. 5.3-003

`en.question` の次の文を、

> In 15% of runs, one source stays unreachable for the remaining run; the other tasks succeed, but users get no report.

次の2文に差し替えます（ほかの文は変えません）。

> In 15% of runs, one source stays unreachable for the remaining run, though other sources often cover its topic. The other tasks succeed, but users get no report.

- 同じ情報源へのやり直しの成功率は書きません（d が正解に近づき、「ずっとつながらない」と食い違うため）。

## 共通

- 上の文以外は変えません。直した文と選択肢・`note`・`explanation` が食い違うと思ったときは、**直さずに**作業メモに書きます。
- `ja` はまだ `todo` なので触りません。
- 各コミットの前に `./dev check` と `./dev py tools/check_ccar_f.py` を単独で実行して通します。語数の警告が出たら、作業メモに書きます（文面はユーザーの指定なので、削りません）。
- 4問が終わったら、この指示書の「状態」を `完了` にし、作業メモを書いてコミットします：`CCAR-F：codex-047 の完了を記録`。

## 作業メモ（Codex が書く）
