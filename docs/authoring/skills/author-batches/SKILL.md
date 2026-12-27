---
name: author-batches
description: 自作の試験問題の試作・量産を、指揮役として進める。「<試験ID> の続きをして」「次のバッチを作って」と頼まれたときに使う。計画、英文、レビュー、直し、和訳の受け渡しを、バッチごとに回す。
---

# 量産の指揮役

渡されるもの：試験ID（例：`ccdv-p`）。なければ、`AGENTS.md` の「3」の表の「作成中」の試験にする。`docs/<試験ID>/` がまだない試験なら、このスキルではなく `docs/authoring/README.md` の「1」から始める。

次の順に読み、そこに書いてあるとおりに進める。決まりは、この入口には書いていない。

1. `~/repos/claude-code-training.claude` で `app/<試験ID>-batches` にいることを確かめる（別の試験が使っていれば、その試験の worktree。違えば、`docs/authoring/README.md` の「1」）。そこの `docs/<試験ID>/README.md` の「1」「2」と、いまの工程の節
2. `docs/authoring/batches.md` の「1」〜「6」（止まったところからなら「8」も）
3. 計画を頼むとき：`docs/authoring/plan-loop.md`
4. 英文ができたら（試作では、試作の全スキルの英文がそろったら）：スキル `author-review`
5. 和訳を渡す・取り込む・確かめるとき：スキル `author-translation-check`

会話が要約されたら、1と2をもう一度読む。
