# Claude Certified Developer – Professional（`ccdv-p`）：レビュー pilot

- 見たコミット：`99c5c964`（1回目）
- 日付：2026-12-26

解く役は「正誤（確信度）」、選択肢だけは「当否（理由）」、現場と設計は確かな指摘の仕分け、突き合わせは OK か指摘の種類を書く。判定が変わったら、同じ行を直す。解く役は、この試作だけ Codex と Claude の両方で行い、「Codex／Claude」の順に書く。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-001 | fix | 1 | ○（5）／○（5） | 外（shape） | OK | OK | OK | 12件が「1時間に」と分かる形にする |
| ccdvp-og-2.1-002 | pass | 1 | ○（5）／○（5） | 当（principle） | OK（1回だけの指摘） | OK | OK | なし |
| ccdvp-og-2.1-003 | fix | 1 | ○（5）／○（5） | 当（principle） | OK | none | missing 1 | 別の口座で試したのはアプリだと書く。「障害のときだけ」を規則に読ませない |
| ccdvp-og-2.2-001 | fix | 1 | ○（5）／○（5） | 当（principle） | OK | OK | missing 1 | 全文を1回で書かせている理由を戻す。3つの割合を、別々の上限と読ませる |
| ccdvp-og-2.2-002 | fix | 1 | ○（5）／○（5） | 外（principle） | OK | none | OK | workspace が何かを書く |
| ccdvp-og-2.4-001 | fix | 1 | ○（5）／○（5） | 当（principle） | OK | OK | 正解の手が not_found | 正解を、資料が裏付ける手に替える（筋を替える） |
| ccdvp-og-2.4-002 | fix | 1 | ○（5）／○（5） | 当（principle） | OK | none | missing 1 | 20秒に読む時間も入ると書く。何に近い10件かを書く |

選択肢だけで当たった数（1回目）：5／7（principle 5、shape 0、guess 0）。外れた2問のうち、2.1-001 は `shape` を理由に誤りの手を選んだ。

解く役の比べ：Codex と Claude は、7問とも正解・確信度5で、`also_defensible` も両方とも空。違いは出なかった。

## ccdvp-og-2.1-001

- 決め手："Replies would take 70% of its capacity, summaries 50% and amounts 10%." と "got an amount wrong in 4% of files; the bank allows 0.5%"
- 指摘：④ 軽い注意「check 12 が1時間あたりと書いていない」 → wording。④「要約の期限がない」 → none：担当者は契約書を見るときに要約を使うと書いてあり、契約書は2営業日後
- 直すこと：問題文の "check 12"
- 確認してほしい点：金額も要約も止めて、返事だけを予備のモデルで続ける答えです。「金額は人が確かめる」手が外れる理由（1時間に60件に対し、12件）は、無理なく読めますか。

## ccdvp-og-2.1-002

- 決め手："although the provider reported no trouble" と "in March, when 12% of calls ended in server errors"
- 指摘：④ 1回目「感染症の質問で、呼び出しの10%以上が拒否されるのは信じにくい（理由が書かれていない）」 → 直さない：2回目は `cause` を合格とした（「多めだが、急に1つの話題が増えたので信じられる」）。③も指摘していない。④「this problem があいまい」 → none：2回とも「要らない停止」と読めている。「止まらないようにする」と書き替えると、上限を35%に上げる誤りが正解に近づく
- 「注意」：なし（G-2.1-a は `compatible`）
- 確認してほしい点：感染症のニュースのあとで質問が増え、Claude の拒否が全体の1割を超えた、という出来事に無理がないか。確認役は、1回目に「信じにくい」、2回目に「信じられる」と、割れました。

## ccdvp-og-2.1-003

- 決め手："these two models and a newer third one share one rate limit" と "for use the next day"
- 指摘：③「対話の待ち時間の上限がないので、全部を到着順に並ばせる手（e）も、断られる呼び出しを減らす」 → none：問題文に "employees wait on" とあり、並ばせると、急がない仕事の後ろで待つ。解く役は2人とも同じ理由で退けた。⑤「別の口座は、アプリの動作を確かめ済みという事実が落ちた」 → 直す。④ 軽い注意「used only in outages が会社の規則とも読める（読むと、正解の b が消える）」 → wording
- 直すこと：問題文の、別の口座の文
- 確認してほしい点：2つ選ぶ問題です。「全部を並ばせる」手が外れることは、「社員が待っている」だけで分かりますか。

## ccdvp-og-2.2-001

- 決め手："99% on output tokens" と "The output limit counts only tokens written."
- 指摘：⑤「全文を1回で書かせているのは、最初にそう作ったから、という事実が落ちた」 → 直す（④も軽い注意で「決まり文句まで Claude に書かせるのは意外」とした）。④ 軽い注意「3つの割合が、1つの上限の内訳に読める」 → wording
- 直すこと：問題文の2か所
- 確認してほしい点：毎回同じ決まり文句（不服申し立ての権利など）まで Claude に書かせていた、という出発点に無理がないか。

## ccdvp-og-2.2-002

- 決め手："a cap reserves no capacity" と "with a cap of 800,000, which its contract promises at any time"
- 指摘：③「上限を60,000にすれば、もっとよい」 → none：同じ手の数字違いで、問うていること（ほかの会社の上限を下げて空ける）は変わらない。④ 軽い注意「workspace が、管理サービスの作業場所か、Claude の側のものか分からない」 → wording
- 直すこと：問題文の "workspace" の初出
- 確認してほしい点：計算で決まる問題です（20社×上限と、残り）。計算の量は多すぎませんか。

## ccdvp-og-2.4-001

- 決め手："that passage was among the candidates for 365 and among the ten for 356"（500問のうち135問は、最初の検索で落ちている）
- 指摘：⑤「質問に用語集の正式用語を足す手そのものは、S204 で確認できない」 → 直す：索引と `chunks/` をもう一度引いたが、ほかの資料にもない。S204 が裏付けるのは、索引を作る前に、箇所ごとに文脈を足す手（用語集を使うことも書いてある）。④ 軽い注意「shop-floor が店の売り場とも読める」 → wording。④「80%は、間違えた質問だけの割合」 → none：答えは段階ごとの数で決まる
- 直すこと：正解の手（計画から）、"shop-floor"

## ccdvp-og-2.4-002

- 決め手："The later records never name the merchant or payout, and rank below 2,000th for the question"
- 指摘：③「全部をたどる手（d）は、並列に取れば15分に間に合う」 → none：20件ずつ4段で8,000ページを超え、1つのプロンプトに入らない。ほとんどは背景で、解く役も2人とも退けた。⑤「20秒に、読む時間も入ることが落ちた」 → 直す。英文の報告にあった「the ten closest in meaning に、何に近いかがない」 → wording
- 直すこと：問題文の2か所
- 確認してほしい点：支払いの記録が、番号で互いを指す1ページのメモになっている、という形に無理がないか。
