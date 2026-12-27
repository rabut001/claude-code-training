# CCDV-P：難しくした見本6問（2026-12-26。ユーザーが確認ずみ）

- ユーザーの答え：2.4-001、4.1-003、5.1-007、6.2-002、7.1-006 は「ちょうどよい」。**1.1-004 は「まだ易しい」**（使わない。別の筋で作り直す）。質問：4.1-003 の「ループ」は一般的な言葉か（公式では "agentic loop"・"agent loop"。何のループかを書く）。5.1-007 の pass@k はガイドの言葉か（ガイドにはない。S205 の記事の言葉）
- アプリの問題ではない。`review/style-check.md` の「途中の作風の確認」を受けて、難しさを決めるために作った
- 今の6問は、3つの役が全部「深さ1（読むだけで解ける）」とした。見本は平均3.1（公式 CCDV-P 2.0、CCDV-F 2.9）。答えを見せない役は6問とも正解。選択肢だけでも6問とも当たった
- 書き方：観察は専門用語のまま書き、意味を説明しない。誤りは、近い仕組みでは正しい手にし、公式のふるまいか用語の理解で外す。値の暗記では決めない
- ページ：`~/repos/claude-code-training.claude/.cache/ccdv-p/user-check/harder.html`

## 1.1-004 を難しくした形

- 問うこと：サブエージェントは新しいコンテキストで始まる。渡るのは、呼ぶときのプロンプトだけ
- 根拠：S147、S115。正解：c

An agent built with the Agent SDK translates product manuals. In the chat, the user tells the main agent which product names must stay in English. The main agent then starts one subagent per chapter, with a prompt that names the chapter file and the glossary file, and all of them run in parallel. The finished chapters follow the glossary, but the product names are translated. In a test without subagents, the main agent left the names in English. Which change best corrects the translations?

- **a** List `AskUserQuestion` in each subagent's tools, so that it can ask the user about the names.（Claude Code removes `AskUserQuestion` from every subagent, even if it is listed.）
- **b** Run the subagents one after another, so that each one starts from the conversation of the one before.（Each subagent starts with a fresh context, whatever the order.）
- **c** Have the main agent put the user's instruction in the prompt that it passes to each subagent.（The prompt is what reaches the subagent; the user's chat with the main agent does not.）
- **d** Give the subagents a model with a larger context window, so that the instruction fits beside the chapter.（The instruction was never in the subagent's context, so size is not the limit.）

## 2.4-001 を難しくした形

- 問うこと：recall@k と groundedness を読み分け、失われた段階を決める
- 根拠：S204。正解：b

A documentation assistant merges BM25 and embedding results into 150 candidate chunks and passes the top five to Claude. On questions with labeled source chunks, recall@150 is close to perfect, but recall@5 is poor. The groundedness score of the answers is high, yet users often say that an answer misses the point. The team can accept slightly slower responses. Which change should it try first?

- **a** Raise the number of candidates that each retriever returns before the merge.（Recall@150 is close to perfect, so more candidates add almost nothing.）
- **b** Rerank the merged candidates before the list is cut to five.（The right chunks are found but ranked below the cut, which is the stage that a reranker repairs.）
- **c** Have Claude check each claim in its answer against the chunks it received.（Groundedness is already high: answers follow the chunks, but the chunks are the wrong ones.）
- **d** Rewrite each question in several ways and pool the results of all versions.（This widens the candidate set, which already holds nearly every source chunk.）

## 4.1-003 を難しくした形

- 問うこと：ツールの失敗は `is_error` で伝える。空の結果は「見つからない」に見える
- 根拠：S63、S10。正解：d

A support agent calls the Messages API in its own loop and looks up orders through an MCP server. Sometimes it tells customers that an order does not exist, although it does. In those runs, Claude's call had the right order number. The server's log shows that the lookup timed out and that the server returned a result with `isError` set to `true`. The next request to Claude contains only a `tool_result` block with empty content. Which change corrects the origin of these wrong answers?

- **a** Set `strict` to `true` on the tool, so that Claude's input always matches the schema.（Claude's call was already correct, so a stricter schema changes nothing.）
- **b** Raise `max_retries` in the Anthropic SDK, so that a lookup that times out is sent again.（`max_retries` covers requests to the Claude API, not the calls that the loop makes to an MCP server.）
- **c** Tell Claude in the system prompt to check the order number again when a result is empty.（The number was right; Claude cannot tell a failed lookup from an empty one.）
- **d** Have the loop set `is_error` on the `tool_result` block and include the error message.（The loop dropped the failure, so Claude read an empty result as a missing order.）

## 5.1-007 を難しくした形

- 問うこと：pass@k は1回でも、pass^k は毎回。いつも頼られる顧客向けのエージェントは後者で決める
- 根拠：S205。正解：b

A support agent resolves customer requests without review, and customers expect it to work every time. The release gate runs every evaluation task ten times and reports pass@10 and pass^10. For a new system prompt, pass@10 is higher than for the current one, while pass^10 is clearly lower. The tasks and graders have not changed. Which reading should decide the release?

- **a** The new prompt is better, because the agent can now solve tasks that it could not solve before.（Pass@10 counts a task that succeeds once in ten attempts, which is not what customers expect.）
- **b** The new prompt makes the agent less reliable, because fewer tasks succeed on every attempt.（Pass^10 measures consistency, which is what a customer-facing agent needs.）
- **c** The result is not usable yet, because both metrics should move together once there are enough trials.（The two metrics move apart as the number of trials grows; they do not converge.）
- **d** The suite is saturated, because the metrics disagree, so harder tasks are needed before a decision.（Saturation means that nearly every task passes, and pass^10 has just fallen.）

## 6.2-002 を難しくした形

- 問うこと：並列には2つの半分がある。Claude がまとめて頼むことと、アプリが同時に動かすこと
- 根拠：S60、S51、S57。正解：a

An agent on the Messages API answers operations questions with read-only tools, and engineers find it slow. The trace of a typical turn shows a short time to first token for every request, high `cache_read_input_tokens`, and several `tool_use` blocks in each of Claude's responses. The tool spans fill most of the turn, and no two of them overlap. Which change would shorten the turn the most?

- **a** Execute the `tool_use` blocks of each response concurrently, and return all results in one user message.（Claude already asks for the calls together; the application runs them one by one.）
- **b** Set `disable_parallel_tool_use` to `false`, and tell Claude to request independent calls together.（Several `tool_use` blocks in one response show that Claude already requests calls in parallel.）
- **c** Lower the effort level, so that Claude spends less time on thinking before each group of tool calls.（The time is in the tool spans, not in Claude's responses.）
- **d** Add a cache breakpoint after the latest tool results, so that each request reads more from the cache.（Cache reads are already high and the first token comes quickly, so there is little left to gain.）

## 7.1-006 を難しくした形

- 問うこと：`allowed_tools` は自動の承認。承認済みの呼び出しは `canUseTool` に届かない
- 根拠：S119。正解：c

An Agent SDK application runs in `default` permission mode. Its agent may read customer records freely, but every deletion needs a verdict from the team's policy service. The `canUseTool` callback asks that service about each `delete_record` call and denies the call when no verdict arrives. `allowed_tools` lists `read_record` and `delete_record`. An audit finds deletions for which the policy service never received a request. Which change closes this gap?

- **a** Set the permission mode to `dontAsk`, so that a deletion without a verdict is denied.（In `dontAsk` mode, tools in `allowed_tools` still run, and the callback is not called.）
- **b** Move `delete_record` to `disallowed_tools`, so that every deletion goes to the callback.（A disallowed tool is denied outright, so no deletion could be made at all.）
- **c** Remove `delete_record` from `allowed_tools`, so that every deletion goes to the callback.（`allowed_tools` approves calls in advance, and approved calls never reach `canUseTool`.）
- **d** Have the callback ask the policy service again until a verdict on the deletion arrives.（The callback was never called for these deletions, so its behavior does not matter.）
