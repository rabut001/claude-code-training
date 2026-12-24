# 計画の例

**見るのは、文章のつなぎ方、欄の分け方、誤りの置き方だけ。** 業界、仕組み、数字、選択肢の組み合わせを、自分の計画に使わない（例1は公開済みの問題の計画）。分類の欄、`basis`、`references`、3つ目の誤りは省いた。

## 例1：`tradeoff`（値で決まる）

```json
"situation": "An insurer has a servicing agent that handles policy-change requests from brokers, such as adding a driver or changing an address. The agent works in a loop of tool calls against the policy system, and its instructions and tool definitions are resent on every turn of that loop. Sessions that the agent does not complete go to the servicing desk. The targets are at least 30% less spend, while the agent still completes at least 90% of sessions; it completes 96% now. A trace review of last month's 10,000 sessions shows when sessions finish and where the spend goes. Of all sessions, 86% complete within 12 turns, 9% complete in turns 13 to 20, 1% complete after turn 20, and the other 4% never complete. Turns after the 12th make up 61% of spend. The 5% of sessions that pass turn 20 account for 38% of spend in their turns after the 20th. In a trial on a smaller model tier, spend fell by 60%, and the agent completed 82% of sessions.",
"keep": ["The agent handles brokers' requests, and sessions it does not complete go to the servicing desk.",
  "The 38% is spend in the turns after the 20th only, not the whole spend of the sessions that pass turn 20."],
"withhold": ["The computed result of any option.", "Which target binds."],
"question": "Which change best meets the spend target without letting completions fall below the floor?",
"correct": [{ "point": "End each session after its 20th turn and pass it to the servicing desk with the agent's notes; accept desk handling for those sessions." }],
"wrong": [
  { "point": "Hand a session to the servicing desk once it reaches 12 turns, with the agent's notes; accept desk handling for those sessions.",
    "why_wrong": "The 9% that complete in turns 13 to 20 are lost, leaving 86%, below the 90% floor." },
  { "point": "Run the servicing agent on the smaller model tier from the trial; accept a model change for every session.",
    "why_wrong": "The trial completed 82% of sessions, below the 90% floor." }],
"avoid": [
  "Correct option, arithmetic: 86 + 9 = 95% still complete (floor 90%); 38% saved (target 30%).",
  "Wrong option (12 turns): ruled out by the 9% in turns 13 to 20. Right if few sessions completed after turn 12.",
  "Wrong option (smaller tier): ruled out by its 82% trial. Right if the trial had met the floor."]
```

- ふつうの助言（もっと安いモデルにする、早く止めるほど節約になる）が誤りになり、数字を読まないと決まらない。
- 計算と順位は `withhold` に入れ、`situation` には事実だけを書く。

## 例2：`symptom`（この現場では効かない）

```json
"situation": "A parcel carrier runs a support assistant that tells customers which day their parcel will arrive. To answer, the assistant calls a tracking tool, which asks the carrier's live tracking service where the parcel is now. If the live service turns a request away, the tool instead returns the parcel's position from a file that is exported every midnight, in the same format. The assistant works out the arrival day from whatever position it is given. For three weeks, about a third of the arrival days it gave were one day too late, so customers were out when their parcels came. A review of the wrong answers found that each one followed correctly from the position the tool had returned, and that this position was where the parcel had been at midnight, although it had moved on since. The team's dashboard has an alert on each of three measures: the tracking tool's error rate, the assistant's reply time, and the share of conversations completed. All three stayed in their usual range for the whole three weeks.",
"keep": ["The tool's two sources: the live service first, the midnight file when it turns a request away, both in the same format.",
  "Each wrong answer followed correctly from the position the tool returned."],
"withhold": ["That the midnight file was answering a large share of lookups.", "That nobody measures which source answers a lookup."],
"question": "Which monitoring strategy would most directly have surfaced this failure?",
"correct": [{ "point": "Record which source supplied the position in each lookup, and alert when the split between sources moves away from its usual level." }],
"wrong": [
  { "point": "Score a daily sample of replies on whether the arrival day follows from the position the tool returned, and alert when the score drops.",
    "why_wrong": "Every wrong answer did follow from the returned position, so the score would have stayed high." }],
"avoid": [
  "Wrong option (score replies): ruled out by 'each one followed correctly'. Right if the assistant misread correct positions.",
  "Not offered, about as good as the correct option: an alert on the age of the position.",
  "Not offered, a fix and not monitoring: retrying the live service."]
```

- 部品とつながりを全部紹介してから、出来事、測ったこと、と進む。
- 原因の名前（ファイルが答えていたこと）は書かず、読み手がつなげられる事実だけを置く。
- いちばんよく見える手（返答の採点）が、「返った位置からは正しく導かれていた」という事実1つで外れる。
