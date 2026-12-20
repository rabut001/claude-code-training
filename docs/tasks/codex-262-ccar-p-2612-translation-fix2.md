# codex-262：CCAR-P 2612 の和訳を直す（7.3-003 の1か所）

- 状態：完了
- 担当：Codex
- ブランチ：`content/translate-ccar-p-2612`（codex-260・codex-261 と同じ）
- 作業フォルダ：`~/repos/claude-code-training.codex`（Codex 用の worktree）
- 前提：codex-261 が完了していること（`783d38e` までコミットされている）。今いるブランチが `content/translate-ccar-p-2612` で、未コミットの変更がないこと。満たしていなければ、何も変えずに止めて、ユーザーに伝える
- 前提として読むもの：`docs/ccar-p-2612/review/translation.md` の「直したあと（codex-261、2026-12-20）」

## 背景

Claude Code が codex-261 の直しを確かめました。直っていないのは、7.3-003 の問題文の1か所だけです。Claude Code が任意の表で、この指摘を誤って 3.7-003 の行に書いていたためです（codex-261 での Codex の判断は正しいものでした）。表は直してあります。ユーザーの決定（2026-12-20）で、この1か所を直します。

## 始めかた

```bash
cd ~/repos/claude-code-training.codex
git status
git branch --show-current
git merge --no-edit app/ccar-p-2612-batches
git log --oneline -3
```

- `git status` で変更が残っていないこと、`git branch --show-current` が `content/translate-ccar-p-2612` であることを確かめてから、`app/ccar-p-2612-batches` を取り込みます（この指示書と、直した `translation.md` が入ります）。
- 取り込んだあと、この指示書があることを確かめます。なければ止めて、ユーザーに伝えます。

## やること

`ccarp2612-og-7.3-003` の `ja.question` の1か所だけを直します。

| 英語 | 今の訳 | 直し方 |
|---|---|---|
| *opens one infrastructure pull request per ticket, with its own summary* | 「チケットごとに独自の要約を付けて、インフラのプルリクエストを1件作ります」 | 「チケットごとに、エージェント自身が書いた要約を付けて、インフラのプルリクエストを1件作ります」 |

- *its own* は、エージェントが書いたという意味です（承認者が差分ではなく読んでいたのは、この要約）。「独自の」だと「固有の」とも読めます。
- 文の残りと、ほかのフィールド・ほかの問題は変えません。直し方が英文と合わないと判断したときは、直さずに作業メモに理由を書きます。

## 確認

```bash
./dev check
./dev validate --strict-counts
./dev py tools/check_ccar_f.py --exam ccar-p-2612
```

- エラー0件で通ること。警告は、前からある語数の警告30件だけのはずです。
- `783d38e` と比べて、変わったのが `ccarp2612-og-7.3-003.json` の `ja.question` だけであること（ほかはバイト単位で同じ）を確かめます。

## コミット

- 1つのコミットにします：`CCAR-P 2612 7.3-003 の和訳を直す（codex-262）`。この指示書の「状態」を `完了` にし、作業メモも同じコミットに入れます。
- push と `main` へのマージはしません。終わったら、ユーザーに伝えます。

## 作業メモ（Codex が書く）

- 開始時の前提はすべて成立。`content/translate-ccar-p-2612`、未コミットの変更なし、HEAD は `783d38e` で、codex-261 の状態は「完了」だった。指定の `app/ccar-p-2612-batches` だけを `12e6033` で取り込み、この指示書とレビュー記録の「直したあと（codex-261、2026-12-20）」を確認した。
- 修正は1問・1か所。`ccarp2612-og-7.3-003` の `ja.question` で「チケットごとに独自の要約を付けて、インフラのプルリクエストを1件作ります」を「チケットごとに、エージェント自身が書いた要約を付けて、インフラのプルリクエストを1件作ります」に置き換えた。
- 判断：英文の主語は Claude Code agent で、`its own summary` はそのエージェントが書いた要約を指す。承認者が差分ではなく要約を読んでいたという後続文とも合うため、指定の直し方をそのまま採用した。文の残り・ほかのフィールド・ほかの問題は変更していない。
- 確認：`./dev check` 成功（161テスト成功、検証・ビルド成功）、`./dev validate --strict-counts` 成功、`./dev py tools/check_ccar_f.py --exam ccar-p-2612` はエラー0件・既存の英文語数の警告30件だけ。
- `783d38e` の `data/questions/` を `.cache/translation-fix2/baseline-783d38e.tar` に保存し、コンテナ内で `.cache/translation-fix2/verify.py` を実行して、全949ファイル（問題948問）のファイル集合と内容を照合。対象以外の全ファイルがバイト単位で一致し、対象ファイルも指定文字列の置換以外は全バイトが一致した。JSONとしても変更は `ja.question` だけであることを確認した。
- Codex による追跡対象の編集は対象の問題JSONとこの指示書だけ。取り込みに含まれるレビュー記録とClaude側の指示書は編集していない。push と `main` へのマージは行っていない。
