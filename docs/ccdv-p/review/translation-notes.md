# Claude Certified Developer – Professional（`ccdv-p`）：和訳の申し送り

書くのは Claude。訳す役（Codex）と、和訳の確認役が読む。どの試験でも効く決まりは、ここに書かず `docs/translation-guide.md` に上げる。

## 1. この試験の特徴

- 選択肢には「やり方, so that ねらい」と「やり方; accept 代償」の2つの形がある。後の形は `docs/translation-guide.md` の「2-3」のとおり、文を切って訳す（「2-3」は `exam.md` に形がある試験だけの決まりだが、この試験でも使う）。
- *limit*（レート制限の枠）と *cap*（1つずつに設定する上限）が同じ問題に出るときは、「制限」と「上限」に分ける。
- *refusal*（Claude が答えを断る）は「拒否」。*reject*（レート制限で受け付けない）は「受け付けない」「受け付けられない」とし、「拒否」にしない。
- *job*：動かす処理なら「ジョブ」、人やサービスの受け持ちなら「仕事」。整備や修理の *job* は「作業」。
- 問いの文（*Which change would most effectively …?*）は、比べる基準（最も効果的に、最も適切に）を落とさない。
- 数字の多い問題文は、1つの数字が何の割合・何の件数かが、日本語だけで分かるように訳す。数字は全部残す。

## 2. 問題ごとの訳し方

| 問題ID | 英語 | 訳し方 | 決めた人・日付 |
|---|---|---|---|
| ccdvp-og-2.1-001 | amounts / standby / together check 12 | 「金額」／「予備のモデル」／12件は、係の全員を合わせて1時間に確認できる数 | Claude・2026-12-26 |
| ccdvp-og-2.1-002 | circuit breaker / turns drafting off / returned no draft / the limit | 「サーキットブレーカー」／「下書きの作成を止める」／「下書きを返さなかった」／ここの *limit* は、作動する割合のしきい値（「上限」としない） | Claude・2026-12-26 |
| ccdvp-og-2.1-003 | tagging jobs / served only in outages / account | 「タグ付けのジョブ」／今まで障害のときに使っていただけ、という事実（「障害時専用」という決まりに読ませない）／「アカウント」 | Claude・2026-12-26 |
| ccdvp-og-2.2-001 | That limit counts only tokens written | *That limit* は、直前の出力トークンの制限。3つの割合は、それぞれ別の制限に対する割合 | Claude・2026-12-26 |
| ccdvp-og-2.2-002 | limit / cap / job reports | 共有の *limit* は「制限」、ワークスペースごとの *cap* は「上限」／「作業報告書」 | Claude・2026-12-26 |
| ccdvp-og-2.4-001 | factory-floor words / formal terms / candidates / passage | 「現場の言葉」／「正式用語」／「候補」／「一節」（問題文・選択肢・`note` でそろえる） | Claude・2026-12-26 |
| ccdvp-og-2.4-002 | mentions / closest in meaning to the question / rank below 2,000th | 「番号で挙げている」／「質問に意味が近い」／順位が2,000位より下 | Claude・2026-12-26 |
