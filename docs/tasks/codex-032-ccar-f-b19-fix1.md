# codex-032：CCAR-F b19 の 4.2-003 を直す（1回目）

- 状態：未着手
- 担当：Codex
- ブランチ：`content/ccar-f-author`
- 作業フォルダ：`~/repos/claude-code-training.codex`
- 手順：`docs/ccar-f/batches.md` の「3. Codex の手順」（取り込み・確認・コミット）
- 前提：codex-031 が完了していること（`content/ccar-f-author` にいて、b19 の6問がコミットされている）。そうでなければ、何も変えずに止めて、作業メモにそう書く

## 背景

レビュー（`docs/ccar-f/review/b19.md`）で、`ccarf-og-4.2-003` が「直す」になりました。正解を隠して解かせると、誤り b（本文中と脚注の引用にも触れる一文を足す）も正解と言えると挙がりました。問題文で引用しているプロンプトの文が「本文中」には触れているのに「脚注」には触れていないので、b が足りない情報を足しているように読めるためです。計画（`plan/d4/ccarf-og-4.2-003.json`）も直してあります。

## やること

| 順 | 問題ID | ファイル |
|---|---|---|
| 1 | `ccarf-og-4.2-003` | `data/questions/ccar-f/d4/ccarf-og-4.2-003.json` |

- `en.question` で引用しているプロンプトの2文目を、本文中の著者・年の形と、番号付きの脚注の両方に触れる文にします。たとえば 'Citations may appear in a reference list at the end, or in the text itself as author-year citations or numbered footnotes.'
- 誤り b（今の `b`）の `note` を、「プロンプトはすでに、本文中の著者・年の形の引用と脚注に触れている。それでも短報は空で返る」という趣旨にします。b の選択肢の文面は変えません。
- ほかの選択肢・`note`・`explanation`・`answer`・参考資料は変えません。語数の目安を超えるときだけ、問題文のほかの部分を最小限に縮め、作業メモに書きます。
- `ja` はまだ `todo` なので触りません。
- 1回のコミットにします：`CCAR-F b19：ccarf-og-4.2-003 を直す（レビュー1回目）`。コミットの前に `./dev check` と `./dev py tools/check_ccar_f.py` を単独で実行して通します。

## 作業メモ（Codex が書く）

