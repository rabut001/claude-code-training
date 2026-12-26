# 計画の例

**自分の問題と同じ形の例だけを見る**（形は割り当て表、`forms.md`）。見るのは、文章のつなぎ方、欄の分け方、誤りの置き方だけ。業界、仕組み、数字、選択肢の組み合わせを、自分の計画に使わない。

| 例 | 形 |
|---|---|
| 例2 | 証拠から原因（`evidence`） |
| 例3 | しくみのふるまい（`mechanism`） |

例1（数値で決まる計画）は外した。公式サンプルに例がなく、手本にしたら数値の問題が増えすぎた（`lessons.md` の L4）。量の分析や、ほかの形で例が要るときは、見本がユーザーに通ってから足す。

分類の欄、`basis`、`references` と、誤りの一部は省いた。

## 2. 例2：`symptom`（証拠から原因。ふつう勧められる手が、ここでは効かない）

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

## 3. 例3：`symptom`（しくみのふるまい）

```json
"tests": "Circuit breaker: when failures persist, fail at once and use a test call to see when to resume. It does a different job from a retry policy, which only spaces out attempts.",
"situation": "A web application calls Claude synchronously, with a long timeout and several retries with exponential backoff. During a platform outage, almost every call timed out. Each request held a server thread until its last retry failed, so no threads were left, and even pages that do not use Claude stopped responding.",
"keep": ["Each request holds a server thread until its last retry fails.", "Pages that do not use Claude also stopped responding."],
"withhold": ["What a circuit breaker does.", "That waiting longer makes this worse."],
"question": "Which change best keeps the application responsive during such an outage?",
"correct": [{ "point": "Put a circuit breaker around the Claude calls, so that after repeated failures new calls fail immediately, and a test call decides when to resume." }],
"wrong": [
  { "point": "Add random jitter and lengthen the backoff, so that retries from many threads do not reach the platform at the same moment.",
    "why_wrong": "Each request would hold its thread even longer." },
  { "point": "Switch the calls to streaming, so that users see the first part of each answer before the whole response is complete.",
    "why_wrong": "No response starts during the outage, so there is no first part to show." }],
"avoid": [
  "Wrong option (jitter and backoff): fails because the thread is held while waiting. Right if the platform were only briefly rate limiting.",
  "Not offered, a different job: a shorter timeout alone."]
```

- 決め手は「スレッドが最後の再試行まで占有される」の1つだけ。3つの誤りは、どれもこの事実と仕組みの理解で外れ、誤りごとの事実は足していない。
- サーキットブレーカーが何をするかは、問題文で説明しない（`withhold`）。数値も業種も要らない。
