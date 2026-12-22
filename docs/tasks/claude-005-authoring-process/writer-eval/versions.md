# 同じ計画から Claude と Codex が書いた英文と、和訳

和訳は Codex が訳し、Claude が確かめたもの。選択肢の `id` は問題ファイルのまま。

## 921・Claude

- ページでの位置：版1。ユーザーの答え（全体像／言葉）：浮かぶ／読める。正解：`c`

A parcel carrier's support assistant tells customers which day their parcel will arrive, based on the position it gets from a tracking tool. The tool asks the carrier's live tracking service; if that service turns the request away, the tool returns the position from a file saved every midnight, in the same format. For three weeks, about a third of the arrival days were one day too late, so customers were out when their parcels came. A review found that each wrong day followed correctly from the position the tool had returned, but that position was where the parcel had been at midnight, before it moved on. The team has alerts on the tool's error rate, the assistant's reply time, and the share of conversations completed, but all three stayed at their usual levels. Which monitoring strategy would most directly have surfaced this failure?

- a: Lower the alert threshold on the tracking tool's error rate, to notify the team of smaller rises in failed lookups.
- b: Score a daily sample of replies on whether the arrival day follows from the position the tool returned, and alert when the score drops.
- c: Record whether the live service or the midnight file answered each lookup, and alert when the file's share rises above its usual level.
- d: Break reply time and completed conversations down by delivery region, and alert when one region departs from its usual level.

荷物の配送会社のサポートアシスタントは、追跡ツールから得た位置情報をもとに、荷物が何日に届くかを顧客に伝えます。ツールは配送会社のリアルタイムの追跡サービスに問い合わせ、そのサービスがリクエストを拒否した場合は、毎日午前0時に保存されるファイルの位置情報を同じ形式で返します。3週間にわたり、配達予定日のおよそ3分の1が本来より1日遅い日付になっていたため、荷物が届いたときに顧客が不在でした。調査の結果、誤った配達予定日はどれも、ツールが返した位置情報からは正しく導かれていましたが、その位置情報は荷物が移動する前の午前0時時点のものでした。チームは、ツールのエラー率、アシスタントの応答時間、完了した会話の割合にアラートを設定していますが、3つとも通常の水準のままでした。この問題を最も直接的に検知できた監視方法はどれですか？

- a: 追跡ツールのエラー率のアラートしきい値を下げ、照会の失敗が少し増えた段階でチームに通知する
- b: 毎日の応答から一部を抜き出し、配達予定日がツールの返した位置情報から導かれているかを採点して、点数が下がったらアラートを出す
- c: 各照会にリアルタイムのサービスと午前0時のファイルのどちらが応答したかを記録し、ファイルが使われる割合が通常の水準を上回ったらアラートを出す
- d: 応答時間と完了した会話を配達地域別に分け、ある地域が通常の水準から外れたらアラートを出す

## 921・Codex

- ページでの位置：版2。ユーザーの答え（全体像／言葉）：浮かぶ／読める。正解：`c`

A parcel carrier's support assistant gives customers arrival estimates using a tracking tool. The tool queries a live service first; if refused, it returns a position from a file exported every midnight, in the same format. For three weeks, a third of estimates were one day late, leaving customers absent at delivery. Review found that every wrong estimate correctly followed the returned position, but that position matched midnight rather than the parcel's later location. The dashboard alerts on tracking tool error rate, reply time, and conversation completion. All stayed within their usual ranges, including when reviewed by delivery region. Which monitoring strategy would most directly have surfaced this failure?

- a: Lower the alert threshold on the tracking tool's error rate to notify the team when a smaller rise in failed lookups occurs.
- b: Grade daily reply samples on whether arrival estimates follow the returned positions, and alert when the share of replies meeting that criterion drops.
- c: Record which source answers each lookup, and alert when the share answered from the midnight file rises above its usual level.
- d: Group reply time and conversation completion by delivery region, and alert when either measure departs from its usual range in a region.

荷物の配送会社のサポートアシスタントは、追跡ツールを使って顧客に配達予定を伝えます。ツールはまずリアルタイムのサービスに問い合わせ、拒否された場合は、毎日午前0時にエクスポートされるファイルの位置情報を同じ形式で返します。3週間にわたり、配達予定の3分の1が1日遅い日付になっていたため、配達時に顧客が不在でした。調査の結果、誤った配達予定はどれも、返された位置情報からは正しく導かれていましたが、その位置情報は荷物がその後に移動した先ではなく、午前0時時点の位置と一致していました。ダッシュボードは、追跡ツールのエラー率、応答時間、会話の完了状況についてアラートを出します。配達地域別に確認した場合も含め、すべて通常の範囲内に収まっていました。この問題を最も直接的に検知できた監視方法はどれですか？

- a: 追跡ツールのエラー率のアラートしきい値を下げ、照会の失敗が少し増えた段階でチームに通知する
- b: 毎日の応答から一部を抜き出し、配達予定が返された位置情報から導かれているかを採点して、この基準を満たす応答の割合が下がったらアラートを出す
- c: 各照会にどの情報源が応答したかを記録し、午前0時のファイルから応答した割合が通常の水準を上回ったらアラートを出す
- d: 応答時間と会話の完了状況を配達地域別にまとめ、ある地域でどちらかの指標が通常の範囲から外れたらアラートを出す

## 922・Codex

- ページでの位置：版2。ユーザーの答え（全体像／言葉）：だいたい浮かぶ／一部で迷う。正解：`a`

A city's housing benefit assistant answers 3,000 resident eligibility questions daily. The assistant and its Claude model run in the city's cloud account, which also holds the published benefit rules. An outside contractor monitors it on a platform outside that account, receiving response times, errors, and token counts. Last spring, a prompt edit led one in eight answers to deny a childcare deduction allowed by the rules. This continued for five weeks while those figures stayed normal. The city must alert the contractor within two days of answers starting to go wrong. Conversation text must stay inside the city's account, even after names are removed; figures may leave. Which monitoring strategy best meets the city's requirements?

- a: Grade daily answer samples against benefit rules with Claude inside the city's account and export scores for alerts; accept city staff retrieving flagged conversations.
- b: Send daily conversation samples with names removed to the contractor's platform for grading and score alerts; accept a redaction step before each transfer.
- c: Break response times, errors, and token counts down by question type for alerts on unusual values; accept maintaining separate thresholds for each type.
- d: Have benefit staff grade weekly answer samples inside the city's account and send error rates for contractor alerts; accept staff hours reserved for reviews.

ある市の住宅給付アシスタントは、受給資格に関する住民からの質問に毎日3,000件回答しています。アシスタントと、それが使うClaude モデルは市のクラウドアカウント内で動作し、公開されている給付規則も同じアカウントに保存されています。外部の委託業者は、そのアカウント外のプラットフォームで応答時間、エラー、トークン数を受け取り、アシスタントを監視しています。昨年の春、プロンプトの編集によって、8件に1件の回答が、規則で認められている育児費用の控除を認めない内容になりました。この状態は5週間続きましたが、これらの数値は正常なままでした。市は、回答が誤り始めてから2日以内に委託業者にアラートを出す必要があります。会話のテキストは、名前を削除しても市のアカウント内にとどめなければなりませんが、数値は外部に出せます。市の要件を最もよく満たす監視方法はどれですか？

- a: 毎日の回答から一部を抜き出し、市のアカウント内でClaudeを使って給付規則に照らして採点し、アラート用に点数を外部に送るとともに、フラグが付いた会話を市の職員が取り出すことを受け入れる
- b: 毎日の会話から一部を抜き出し、名前を削除して委託業者のプラットフォームに送り、採点と点数に基づくアラートを行うとともに、転送のたびに秘匿化の手順を挟むことを受け入れる
- c: 応答時間、エラー、トークン数を質問の種類別に分けて異常値にアラートを出すとともに、種類ごとに別々のしきい値を維持することを受け入れる
- d: 給付担当の職員が、毎週の回答から一部を抜き出して市のアカウント内で採点し、委託業者のアラート用に誤答率を送るとともに、確認のために職員の作業時間を確保することを受け入れる

## 922・Claude

- ページでの位置：版1。ユーザーの答え（全体像／言葉）：浮かぶ／読める。正解：`a`

A city's housing office runs an assistant that answers residents' questions about who qualifies for a housing benefit. The assistant, the Claude model it calls, and the published benefit rules are all in the city's cloud account. An outside contractor is on call to fix the assistant and watches it on the contractor's own monitoring platform, which receives response times, errors, and token counts. Last spring, after a prompt edit, about one answer in eight wrongly said that childcare costs could not be deducted from income. This lasted five weeks, while the platform's figures looked normal. The city now wants the contractor to be alerted within two days when answers start to go wrong. The text of conversations must not leave the city's account, even with names removed, but figures about them may. Which monitoring strategy best meets the city's requirements?

- a: Grade a sample of each day's answers inside the city's account with a Claude model, and send the platform only the scores to alert on; accept that city staff look up the low-scoring conversations.
- b: Remove names from a sample of each day's conversations, send them to the platform, and grade them there to alert on a drop in the scores; accept a redaction step before each transfer.
- c: Send response time, errors, and token counts to the platform separately for each type of question, and alert when any type departs from its normal range; accept separate thresholds to maintain for each type.
- d: Have benefit staff check a sample of each week's answers against the published rules inside the city's account, and send the contractor the error rate; accept staff hours set aside for each review.

ある市の住宅担当部署は、住宅給付を受けられるのは誰かという住民からの質問に答えるアシスタントを運用しています。アシスタント、アシスタントが呼び出すClaude モデル、公開されている給付規則は、すべて市のクラウドアカウント内にあります。外部の委託業者がアシスタントの修正に備えて待機し、自身の監視プラットフォームで応答時間、エラー、トークン数を受け取って監視しています。昨年の春、プロンプトの編集後、およそ8件に1件の回答が、育児費用を所得から控除できないと誤って伝える内容になりました。この状態は5週間続きましたが、プラットフォームの数値は正常に見えていました。市は現在、回答が誤り始めたときに、2日以内に委託業者にアラートが届くことを求めています。会話のテキストは、名前を削除しても市のアカウントから出してはいけませんが、会話に関する数値は外部に出せます。市の要件を最もよく満たす監視方法はどれですか？

- a: 毎日の回答から一部を抜き出し、市のアカウント内でClaude モデルを使って採点し、アラート用に点数だけをプラットフォームに送るとともに、点数の低い会話を市の職員が調べることを受け入れる
- b: 毎日の会話から一部を抜き出して名前を削除し、プラットフォームに送ってそこで採点し、点数の低下にアラートを出すとともに、転送のたびに秘匿化の手順を挟むことを受け入れる
- c: 応答時間、エラー、トークン数を質問の種類ごとに分けてプラットフォームに送り、いずれかの種類が通常の範囲から外れたらアラートを出すとともに、種類ごとに別々のしきい値を維持することを受け入れる
- d: 給付担当の職員が、毎週の回答から一部を抜き出して市のアカウント内で公開されている規則に照らして確認し、委託業者に誤答率を送るとともに、確認のたびに職員の作業時間を確保することを受け入れる

## 923・Codex

- ページでの位置：版1。ユーザーの答え（全体像／言葉）：だいたい浮かぶ／一部で迷う。正解：`b`

An IT operations team runs 400 agent sessions nightly, one per branch office. Each session checks backups and opens a ticket for every failure. Staff interpret no tickets as healthy backups. Sessions log an error after model request retries fail and usually continue to the next backup. One night, six sessions stopped after one error each, leaving failures unticketed until a restore nine days later. The team's log summaries include `session 087: 02:11 error, retries used up; 02:12 next job started; 02:31 finished` and `session 212: 02:14 error, retries used up; no later entries`; the other five stopped sessions resemble 212. The sole alert triggers above 60 errors hourly across sessions. That night's peak was 28; ordinary nights peak at 25 to 35. Which alert would most effectively have surfaced this failure?

- a: Set the alert threshold to 20 errors per hour across all sessions, and notify the team whenever that threshold is exceeded.
- b: Track each session's log and notify the team when an error is followed by no further activity and no recorded finish.
- c: Measure the share of sessions that finish each night, and notify the team when that share falls below 95% of sessions.
- d: Count errors separately for each session, and notify the team whenever a session records more than three errors during a single night.

あるIT運用チームは、毎晩、支店ごとに1つずつ、計400のエージェントセッションを実行しています。各セッションはバックアップを確認し、失敗するたびにチケットを作成します。担当者は、チケットがなければバックアップは正常だと判断しています。再試行してもモデルへのリクエストが失敗すると、セッションはエラーをログに記録し、通常は次のバックアップに進みます。ある晩、6つのセッションがそれぞれ1件のエラーの後に停止し、9日後に復元するまで、失敗したバックアップのチケットが作成されないままでした。チームのログの要約には、`session 087: 02:11 エラー、再試行回数を使い切った; 02:12 次のジョブを開始; 02:31 完了` と `session 212: 02:14 エラー、再試行回数を使い切った; 以降の記録なし` があり、停止したほかの5つのセッションも212と同様です。唯一のアラートは、全セッションを合わせた1時間のエラー数が60件を超えると発報します。その晩のピークは28件で、通常の晩のピークは25～35件です。この問題を最も効果的に検知できたアラートはどれですか？

- a: 全セッションを合わせた1時間のエラー数のアラートしきい値を20件に設定し、そのしきい値を超えるたびにチームに通知する
- b: 各セッションのログを追跡し、エラーの後に活動がなく、完了も記録されていない場合にチームに通知する
- c: 毎晩完了するセッションの割合を測定し、全セッションの95%を下回ったらチームに通知する
- d: セッションごとにエラー数を数え、1つのセッションが一晩で3件を超えるエラーを記録するたびにチームに通知する

## 923・Claude

- ページでの位置：版2。ユーザーの答え（全体像／言葉）：だいたい浮かぶ／一部で迷う。正解：`d`

Every night, an IT operations team runs 400 Claude agent sessions, one for each branch office. Each session checks its office's backup jobs and opens a ticket for every failed backup, so the team takes no ticket to mean healthy backups. The team's only alert fires when all sessions together log more than 60 errors in an hour; an ordinary night's busiest hour has 25 to 35. One night, the busiest hour had 28, but six sessions stopped partway, and failed backups at those offices got no ticket. Nobody noticed until one office needed a restore nine days later. The log of each stopped session ends with its only error, a model request that still failed after retries; in session 212, this was at 02:14. Session 087 logged the same error at 02:11, but started its next backup job at 02:12 and finished. Which alert would most effectively have surfaced this failure?

- a: Lower the hourly alert from 60 errors to 20, a level that a night like this one crosses.
- b: Track the share of sessions that finish each night, and alert when it falls below 95%.
- c: Count the errors in each session, and alert when a single session records more than three in one night.
- d: Follow each session's log, and alert when a session records an error and then shows no further activity and no finish.

あるIT運用チームは、毎晩、支店ごとに1つずつ、計400のClaudeエージェントセッションを実行しています。各セッションは担当する支店のバックアップジョブを確認し、失敗したバックアップごとにチケットを作成するため、チームはチケットがなければバックアップは正常だと判断しています。チームの唯一のアラートは、全セッションを合わせて1時間に60件を超えるエラーがログに記録されると発報し、通常の晩で最もエラーが多い1時間は25～35件です。ある晩、最もエラーが多い1時間は28件でしたが、6つのセッションが途中で停止し、それらの支店で失敗したバックアップのチケットが作成されませんでした。9日後、ある支店で復元が必要になるまで誰も気づきませんでした。停止した各セッションのログは、そのセッションで唯一のエラー（再試行してもモデルへのリクエストが失敗したという記録）で終わっており、session 212では02:14に記録されていました。session 087は02:11に同じエラーを記録しましたが、02:12に次のバックアップジョブを開始して完了しました。この問題を最も効果的に検知できたアラートはどれですか？

- a: 1時間あたりのエラー数のアラートしきい値を60件から20件に下げ、この晩のような場合に超える水準にする
- b: 毎晩完了するセッションの割合を追跡し、95%を下回ったらアラートを出す
- c: 各セッションのエラー数を数え、1つのセッションが一晩で3件を超えるエラーを記録したらアラートを出す
- d: 各セッションのログを追跡し、セッションがエラーを記録した後に活動がなく、完了もしていない場合にアラートを出す
