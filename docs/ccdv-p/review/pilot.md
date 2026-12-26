# Claude Certified Developer – Professional（`ccdv-p`）：レビュー pilot

- 見たコミット：`99c5c964`（1回目）、`205c5c89`（2回目。用紙は 2.1-003、2.2-001、2.4-001、2.4-002 の4問。2.1-001 と 2.2-002 は言い方だけの直しなので、差分を読んだ）
- 日付：2026-12-26

解く役は「正誤（確信度）」、選択肢だけは「当否（理由）」、現場と設計は確かな指摘の仕分け、突き合わせは OK か指摘の種類を書く。判定が変わったら、同じ行を直す。解く役は、この試作だけ Codex と Claude の両方で行い、「Codex／Claude」の順に書く。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-001 | pass | 2 | ○（5）／○（5） | 外（shape） | OK | OK | OK | 直した：12件が「1時間に」と分かる形にした |
| ccdvp-og-2.1-002 | pass | 1 | ○（5）／○（5） | 当（principle） | OK（1回だけの指摘） | OK | OK | なし |
| ccdvp-og-2.1-003 | pass | 2 | ○（5。ほかの候補 e を自分で退けた）／○（5） | 当（principle） | OK | none | OK | 直した：別の口座で試したのはアプリだと書き、「今まで障害のときだけ」にした |
| ccdvp-og-2.2-001 | pass | 2 | ○（5）／○（5） | 当（principle） | OK | OK | OK | 直した：「最初に作ったときのまま」を足し、3つの割合を別々の制限と読めるようにした |
| ccdvp-og-2.2-002 | pass | 2 | ○（5）／○（5） | 外（principle） | OK | none | OK | 直した：Claude workspace と書いた |
| ccdvp-og-2.4-001 | pass | 2 | ○（5）／○（5） | 当（principle） | OK | OK | OK | 筋を替えた：正解を「用語集を最初の検索で使う」手にした。shop-floor → factory-floor |
| ccdvp-og-2.4-002 | pass | 2 | ○（5）／○（5） | 当（principle） | OK | none | OK | 直した：「質問に意味が近い10件」「引いて読むまで約20秒」 |

選択肢だけで当たった数：5／7（principle 5、shape 0、guess 0）。外れた2問のうち、2.1-001 は `shape` を理由に誤りの手を選んだ。2回目の4問は 4／4（principle 4）で、7問の数は変わらない。

解く役の比べ（Codex／Claude）：1回目の7問も2回目の4問も、両方とも全問正解・確信度5。違いは1つだけで、2回目の 2.1-003 で、Codex だけが誤りの e を `also_defensible` に挙げた（自分で退けている）。Claude は、どの回も `also_defensible` が空だった。

## ccdvp-og-2.1-001

- 決め手："Replies would take 70% of its capacity, summaries 50% and amounts 10%." と "got an amount wrong in 4% of files; the bank allows 0.5%"
- 指摘：④ 軽い注意「check 12 が1時間あたりと書いていない」 → wording。④「要約の期限がない」 → none：担当者は契約書を見るときに要約を使うと書いてあり、契約書は2営業日後
- 直したこと（8e62207a）："Of about 60 files arriving hourly, the desk's filing clerks can together check 12."
- 確認してほしい点：金額も要約も止めて、返事だけを予備のモデルで続ける答えです。「金額は人が確かめる」手が外れる理由（1時間に60件に対し、12件）は、無理なく読めますか。

## ccdvp-og-2.1-002

- 決め手："although the provider reported no trouble" と "in March, when 12% of calls ended in server errors"
- 指摘：④ 1回目「感染症の質問で、呼び出しの10%以上が拒否されるのは信じにくい（理由が書かれていない）」 → 直さない：2回目は `cause` を合格とした（「多めだが、急に1つの話題が増えたので信じられる」）。③も指摘していない。④「this problem があいまい」 → none：2回とも「要らない停止」と読めている。「止まらないようにする」と書き替えると、上限を35%に上げる誤りが正解に近づく
- 「注意」：なし（G-2.1-a は `compatible`）
- 確認してほしい点：感染症のニュースのあとで質問が増え、Claude の拒否が全体の1割を超えた、という出来事に無理がないか。確認役は、1回目に「信じにくい」、2回目に「信じられる」と、割れました。

## ccdvp-og-2.1-003

- 決め手："these two models and a newer third one share one rate limit" と "for use the next day"
- 指摘：③「対話の待ち時間の上限がないので、全部を到着順に並ばせる手（e）も、断られる呼び出しを減らす」 → none：問題文に "employees wait on" とあり、並ばせると、急がない仕事の後ろで待つ。解く役は2人とも同じ理由で退けた。⑤「別の口座は、アプリの動作を確かめ済みという事実が落ちた」 → 直す。④ 軽い注意「used only in outages が会社の規則とも読める（読むと、正解の b が消える）」 → wording
- 直したこと（ca015878）：別の口座の文と、語数を収めるための言い換え。2回目：④⑤は OK。③はもう一度 e を挙げ、Codex の解く役も e を候補に挙げたが、自分で退けた："FIFO processing would make employees wait behind tagging jobs instead of freeing capacity for interactive traffic."
- 確認してほしい点：2つ選ぶ問題です。「全部の呼び出しを到着順に並ばせる」手は、断られる呼び出しを減らすので、正解にも見えます。「社員が待っている」だけで外せますか。外しにくければ、問いを「社員を待たせずに」と分かる形に直します。

## ccdvp-og-2.2-001

- 決め手："99% on output tokens" と "The output limit counts only tokens written."
- 指摘：⑤「全文を1回で書かせているのは、最初にそう作ったから、という事実が落ちた」 → 直す（④も軽い注意で「決まり文句まで Claude に書かせるのは意外」とした）。④ 軽い注意「3つの割合が、1つの上限の内訳に読める」 → wording
- 直したこと（07ac4563）：問題文の2か所。2回目は、③④⑤とも OK
- 確認してほしい点：毎回同じ決まり文句（不服申し立ての権利など）まで Claude に書かせていた、という出発点に無理がないか。

## ccdvp-og-2.2-002

- 決め手："a cap reserves no capacity" と "with a cap of 800,000, which its contract promises at any time"
- 指摘：③「上限を60,000にすれば、もっとよい」 → none：同じ手の数字違いで、問うていること（ほかの会社の上限を下げて空ける）は変わらない。④ 軽い注意「workspace が、管理サービスの作業場所か、Claude の側のものか分からない」 → wording
- 直したこと（ae304d6c）："its own Claude workspace"
- 確認してほしい点：計算で決まる問題です（20社×上限と、残り）。計算の量は多すぎませんか。

## ccdvp-og-2.4-001

- 決め手："that passage was among the candidates for 365 and among the ten for 356"（500問のうち135問は、最初の検索で落ちている）
- 指摘：⑤「質問に用語集の正式用語を足す手そのものは、S204 で確認できない」 → 直す：索引と `chunks/` をもう一度引いたが、ほかの資料にもない。S204 が裏付けるのは、索引を作る前に、箇所ごとに文脈を足す手（用語集を使うことも書いてある）。④ 軽い注意「shop-floor が店の売り場とも読める」 → wording。④「80%は、間違えた質問だけの割合」 → none：答えは段階ごとの数で決まる
- 直したこと（693e0f79、df2c2967、205c5c89）：計画の1回目の直し（箇所の側に現場の言葉を足す）は、確認役が「質問の側に足すほうが簡単なのに、選択肢にも、ふさぐ事実にもない」と不合格にした。正解を「用語集を最初の検索で使い、2つの言葉を対応させる」にして、どちらの作り方も含めた。次の確認で不合格なし。2回目のレビューは、①〜⑤とも指摘なし（S204 が裏付ける）
- 確認してほしい点：筋を替えた問題です。数字が多い（500・365・356・340・300・9・80%）ので、読みながら追えるか。用語集を「どの段階で使うか」で答えが決まることが伝わるか。

## ccdvp-og-2.4-002

- 決め手："The later records never name the merchant or payout, and rank below 2,000th for the question"
- 指摘：③「全部をたどる手（d）は、並列に取れば15分に間に合う」 → none：20件ずつ4段で8,000ページを超え、1つのプロンプトに入らない。ほとんどは背景で、解く役も2人とも退けた。⑤「20秒に、読む時間も入ることが落ちた」 → 直す。英文の報告にあった「the ten closest in meaning に、何に近いかがない」 → wording
- 直したこと（b8eb13f4）：問題文の2か所。2回目：④⑤は OK。③の `numbers` は、1回目と同じく「全部をたどる手は、並列なら時間に間に合う」 → none（1回目と同じ理由）
- 確認してほしい点：支払いの記録が、番号で互いを指す1ページのメモになっている、という形に無理がないか。
