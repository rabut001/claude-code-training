# codex-030：CCAR-F 1.5-003 を直す（b04、作風の確認の指摘、1回目）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」（取り込み・確認・コミット）
- 前提：codex-029 が完了していること（`content/ccar-f-author` にいて、b18 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 背景

ユーザーの作風の確認で、`ccarf-og-1.5-003` が ng になりました（`docs/ccar-f/review/style-check.md`）。

> 問題文の "several seconds earlier than their logged blocks" の「数秒」をやめる。`PostToolUse` は結果が返った直後に動き、発動までに数秒かかるわけではないので、「直後」などの表現にする（例：返金が完了した直後にブロックが記録された、と読める形）。ほかはこのままでよい

計画（`plan/d1/ccarf-og-1.5-003.json`）の `situation` も、これに合わせて直してあります。

## やること

| 順 | 問題ID | ファイル |
|---|---|---|
| 1 | `ccarf-og-1.5-003` | `data/questions/ccar-f/d1/ccarf-og-1.5-003.json` |

- `en.question` の最後から2文目（"Nevertheless, payment records show all 19 refunds completed several seconds earlier than their logged blocks."）だけを直します。「各ブロックは、その返金が完了した直後に記録された」と読める文にします。たとえば "Nevertheless, payment records show all 19 refunds completed, each block logged right after its refund had completed."
- 「数秒」など、遅れを表す言い方は使いません。フックのイベントの名前、"too late"、`PostToolUse` は、問題文に出しません（計画のとおり）。
- 選択肢、`note`、`explanation`、`answer`、参考資料は変えません。直した文と食い違うところがあるときだけ、最小限で直し、作業メモに書きます。
- `ja` はまだ `todo` なので触りません。
- 1回のコミットにします：`CCAR-F b04：ccarf-og-1.5-003 を直す（作風の確認の指摘）`。コミットの前に `./dev check` と `./dev py tools/check_ccar_f.py` を単独で実行して通します。

## 作業メモ（Codex が書く）

