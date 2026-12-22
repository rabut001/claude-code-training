# 計画の `situation` の書き方（計画を書くサブエージェントへの指示）

`situation` は、**その場にいなかった同僚に、このシステムで何が起きているかを説明する文章**です。Codex はこれを読んで問題文を書きます。

## 書き方

1. 初めに、現場の流れを思い描く。だれが使い、何が何を呼び、ふだんどう動き、どこで問題が起きたか。
2. 次の順に、つながった英文で書く：だれの、どんなシステムか → 各部分の役目と、つながり方 → 目的や約束 → 起きたこと・測ったこと → 制限。
3. 名前の付いた物は、初めて出すときに、何か・何のための物かを書く。
4. 文どうしの関係（原因、時、対比、目的）を書く。**書いてよいのは、事実から言える関係だけ。** 答えになる関係は書かず、`withhold` に入れる。
5. 数字は、何の割合か、何から何までかが分かる文に入れる。
6. Codex への指示（"State …"、"Do not say …"、"Keep the stem …"）を混ぜない。次の欄に分ける。

| 欄 | 書くこと |
|---|---|
| `show` | 材料の見せ方（引用の形、文章で要約する、語数） |
| `withhold` | 問題文に書かないこと |
| `keep` | 英文で落としてはいけない事実。だれが・何のために、正解を決める事実、誤りを退ける事実 |
| `question` | 最後の問いの例 |

## 書き直すとき

- **事実を足さない、減らさない、強めない。** 数字、名前、向き、範囲は元のまま。元にない目的や理由は作らず、「足りない事実」として報告する。
- `situation` のほかの欄は変えない。

## 例1（symptom）

```json
"situation": "A network of specialty clinics uses an orchestrator agent to prepare a packet for each patient who is referred to it. When a referral form arrives, the orchestrator starts three subagents at the same time and gives each of them the form. The coverage subagent checks the patient's plan with the payer and decides whether the clinic is in network or out of network for that plan. The cost subagent computes what the patient will pay out of pocket, using the clinic's fee schedule for the network status. The scheduling subagent offers appointment slots. The orchestrator then assembles the packet from the three reports. Last month it prepared 2,800 packets, and 196 of them showed the wrong out-of-pocket cost. In all 196, the network status that the coverage subagent decided differs from the one written on the referral form, and billing staff confirmed that the coverage subagent was right. The cost in each of these packets matches the fee schedule for the status on the form, and every packet carries exactly the figure its cost subagent reported.",
"show": ["Describe the design and the month of traces in prose."],
"withhold": ["The cause: that the cost step needs the coverage result but does not wait for it."],
"keep": ["The three subagents start together, and each gets the form.", "Whose network status it is: the clinic's, for the patient's plan.", "Billing staff confirmed the coverage subagent's status."],
"question": "What is the most likely root cause?"
```

## 例2（tradeoff。事実の関係だけを書き、計算や順位は書かない）

```json
"situation": "A freight forwarder promises its customers a quote within 2 hours, but today only 71% of quotes go out in that time. Its operations leadership wants 95% this year and will fund one Claude feature, judging proposals first on that promise; the feature must also cost under $12,000 a month. The team ran trials of four proposals. In the first, Claude drafts every quote and pricing staff approve it before it is sent; 96% of quotes went out on time, on standard and non-standard lanes alike, for $9,000 a month. The second …",
"withhold": ["Any calculation or ranking, and which figure decides."],
"keep": ["The 2-hour promise is why leadership is funding a feature."]
```
