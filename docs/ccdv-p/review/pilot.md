# Claude Certified Developer – Professional（`ccdv-p`）：レビュー pilot（作り直した7問）

- 前の方針で書いた7問のレビューは、`2c6a2afa` のこのファイルにある。ここは、新しい方針でいちから作り直した同じ ID の7問だけを書く。**作り直しで状態をリセットし、回は1から数える**（2026-12-26、ユーザー）
- 見たコミット：1回目は `ba8f16b4` の英文（7問）、2回目は `8c04bbcf` の英文（用紙は 2.1-001、2.1-003、2.4-002 の3問）。3回目は 2.1-003 の言い方だけの直しなので、差分を読んだ
- 日付：2026-12-26
- **2.4-001 は、2026-12-27 に `h2`（難しさの作り直し）で作り直した。** 下の記録は前の版のもの（新しい記録は `review/h2.md`）

解く役は「正誤（確信度）」、選択肢だけは「当否（理由）」、現場と設計は確かな指摘の仕分け、突き合わせは OK か指摘の種類を書く。判定が変わったら、同じ行を直す。解く役は、1回目だけ Codex と Claude の両方で行い、「Codex／Claude」の順に書く（2回目は Codex だけ）。

| 問題ID | 判定 | 回 | 解く役 | 選択肢だけ | 現場 | 設計 | 突き合わせ | 直すこと（1行） |
|---|---|---|---|---|---|---|---|---|
| ccdvp-og-2.1-001 | pass | 2 | ○（5） | 当（principle） | OK | OK | OK（1回目） | 直した：選択肢 a と c の具体さをそろえた（1回目は `shape`）。"most recent failover" |
| ccdvp-og-2.1-002 | pass | 1 | ○（5）／○（5） | 当（principle） | OK | none | OK | なし |
| ccdvp-og-2.1-003 | pass | 3 | ○（5） | 当（principle） | OK | OK | OK（1回目） | 直した：正解 b を「対話用の呼び出し」に限った。"so far used only during outages" |
| ccdvp-og-2.2-001 | pass | 1 | ○（4。d を条件つきで候補に挙げた）／○（5） | 当（principle） | OK | none | OK | なし |
| ccdvp-og-2.2-002 | pass | 1 | ○（5）／○（5） | 当（principle） | OK | OK | OK | なし |
| ccdvp-og-2.4-001 | pass | 1 | ○（5）／○（5） | 外（shape） | OK | OK | OK | なし |
| ccdvp-og-2.4-002 | pass | 2 | ○（5） | 外（principle） | OK | none | OK（1回目） | 直した：*background events* などの紛らわしい言葉、選択肢 a と b |

選択肢だけで当たった数（最後の形）：5／7（principle 5、shape 0、guess 0）。外れた2問のうち、2.4-001 は `shape` を理由に誤りの手を選んだ。1回目は 6／7（principle 4、shape 2）。

解く役の比べ（1回目、Codex／Claude）：両方とも7問全問正解。違いは 2.2-001 だけで、Codex は確信度4で d を条件つきの候補に挙げ、Claude は確信度5で候補なし。

## ccdvp-og-2.1-001

- 決め手："chat requests succeeded, but every document-extraction request returned an invalid-request error" と "The same extraction requests succeed with this model on the first platform."
- 指摘：②「互換性の差に具体的に触れるのは正解だけ」（`shape`） → 直した。④ 軽い注意「last が『最後の』とも読める」 → wording。④「エラーの文面を読んだかが書かれていない」 → none：読んだことを書くと、原因（対応しない機能）を教えてしまう
- 直したこと（e85323eb）：a は「2つ目のプラットフォームが断る要求」に触れ、c は短くした。2回目は ② が `principle`
- 確認してほしい点：見本2から作りました。抽出だけが失敗する理由（プラットフォームごとに対応する機能が違う）は、問題文に書いていません。難しすぎませんか。

## ccdvp-og-2.1-002

- 決め手："Each request held a server thread until its last retry failed, so in time no threads were left."
- 指摘：③「Claude の呼び出しに使うスレッドの数に上限を付け、超えたらすぐ断る手のほうが簡単」 → none：選択肢になく、計画の `avoid` で「同じくらい有効な手」として外している。④も同じ手に気づいたうえで合格とした
- 確認してほしい点：見本1とほぼ同じです。選択肢の外に、「タイムアウトを短くする」「専用のスレッドプールに分ける」という手もありますが、選択肢の中ではサーキットブレーカーに決まる、で違和感はありませんか。

## ccdvp-og-2.1-003

- 決め手："These models and a newer third one share one limit." と "for background jobs that tag documents, whose results no user waits for"
- 指摘：③「b は断られた呼び出しをすべて送るので、裏のジョブが予備の枠を先に使い、対話用が増えるとは限らない」 → 直した：b を "the interactive calls" に限った。④ 軽い注意「used only during outages が、障害専用という決まりにも読める」（1・2回目） → wording。④「Batch API もある」 → none：「それぞれ効くものを2つ」と聞いているので、選択肢にない手は正誤に関わらない
- 直したこと（f2c3f9c8 と、3回目の言い方の直し）
- 確認してほしい点：2つ選ぶ問題です。誤りの d（対話用に別の API キーを持たせる）は、「上限は組織の単位で決まる」と知っていないと外せません。知識の細かさとして適切ですか。

## ccdvp-og-2.2-001

- 決め手："Output tokens per minute are close to their limit, but requests and input tokens are far below theirs."
- 指摘：①（Codex）と③「最大出力の設定の分だけ枠を押さえる仕組みなら、d も効く。問題文に、上限の数え方がない」 → none：Claude API では、出力の上限は生成した分だけを数え、最大出力を大きくしても不利にならない（S12 に明記）。問題文に "through the Claude API" とある。数え方を書くと、問う仕組みを教えることになる（`exam.md` の「7」）。Codex も、d では "actual report output remains unchanged" と書き、b を選んだ。④ 軽い注意「binding は法律の意味にも読める」 → none：ガイドの用語
- 確認してほしい点：d（1回の最大出力を下げる）を外すには、「出力の上限は、実際に書いた分だけを数える」という知識が要ります。前の版では問題文に説明を書いていましたが、新しい方針で消しました。Codex はここで少し迷いました。このままでよいですか。

## ccdvp-og-2.2-002

- 決め手："jobs finish no faster than before the workers were added, and most calls return rate-limit errors"
- 指摘：④ 軽い注意「Batch API や上限の引き上げも考える。急ぐかどうかが書かれていない」 → none：選択肢になく、毎晩キューが空になることで、待たせてよいと読める
- 確認してほしい点：見本3とほぼ同じです。実際には、急がない仕事なら Batch API に回す手もあります。選択肢にないので正解は決まりますが、気になりますか。

## ccdvp-og-2.4-001

- 決め手："That passage is almost always among the candidates, but it is often too far down the list to be passed on."
- 指摘：④ 軽い注意「まず、渡す件数を増やしてみる」 → none：選択肢になく、"to keep prompts short" がふさいでいる
- 確認してほしい点：見本4とほぼ同じです。hybrid search を「キーワード検索と埋め込み検索の結果を統合する」と1か所だけ説明しています。構成の説明として残してよいですか。

## ccdvp-og-2.4-002

- 決め手："Only the first record mentions the payout; the others rank very far down the results, so answers stop at the batch ID."
- 指摘：④ 1回目「*background events* の意味が分からない」（1人目は不合格、もう1人は軽い注意） → wording。②「遅れの記録と入金の記録が一緒に、という言い方から、つながりが読める」（`shape`） → 直した。③（1・2回目）「ID をコードで全部たどればよい」「結果をもっと多く渡せばよい」 → none：関係のない出来事も多く挙がり、どれが大事かは案件で違う。ほかの記録の順位はずっと下。①は、1回目も2回目も同じ事実で退けている
- 直したこと（8c04bbcf）：書き出し、*unrelated to the delay*、選択肢 a と b。2回目は ② が外れ（`principle`）
- 確認してほしい点：入金の記録 → バッチの記録 → 次の記録、と ID でつながることが、1回読んで追えますか。問題文は、上限ちょうどの100語です。
