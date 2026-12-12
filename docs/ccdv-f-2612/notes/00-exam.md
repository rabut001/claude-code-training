# CCDV-F（2026/12/07 以降）まとめ資料：試験全体

CCDV-F（試験ID `ccdv-f-2612`）のまとめ資料のうち、分野をまたぐ内容です（`docs/tasks/claude-003-ccdv-f-2612-roadmap.md` の工程2）。
スキルごとの内容は `ts/<スキル>.md` にあります。書き方の決まりは `README.md` にあります。日本語で書くのは、この冒頭の説明だけで、それ以外はすべて英語です（根拠は `[S01]` などの資料の番号）。

- 状態：試作の範囲（D2 のスキル 2.1・2.4）に必要な部分を書いた。「6」の差の一覧は、書いたスキルの分だけ
- verified：2026-12-11

## 1. Exam format

From the exam guide v1.1, effective December 7, 2026 [S01]:

- 70 items, of which 60 are scored and 10 are unscored; unscored items are not identified. Scenario-based multiple-choice items; each item states how many responses to select.
- 120 minutes. Scaled score 100–1,000; passing score 720. The score report also gives percent correct by domain.
- Domains and weights: D1 17%, D2 20%, D3 8%, D4 10%, D5 12%, D6 15%, D7 8%, D8 10%.
- Items are written against the 24 skills in section 5 of the guide. **There is no fixed scenario bank** (unlike CCAR-F): each item carries its own situation.

## 2. Skills

The guide lists skills by name only. Our numbers (roadmap, section 2-1) are by order within each domain and are used in item IDs and file names.

| Skill | Title | Guide's verb | Main pattern (planning hint) |
|---|---|---|---|
| 1.1 | Architecture and Runtime Selection | Evaluating | tradeoff |
| 1.2 | Agent SDK Construction and Hooks | Building and correcting | direct / symptom |
| 1.3 | Agent Pattern Diagnosis | Analyzing | symptom |
| 2.1 | Messages API Mechanics | Applying | direct / knowledge |
| 2.2 | Application Boundary and Surface Behavior | Evaluating | tradeoff |
| 2.3 | Configuration and SDLC Integration | Determining | direct / symptom |
| 2.4 | Integration Resilience | Analyzing | symptom |
| 3.1 | Claude Code Operation | Operating | direct / knowledge |
| 3.2 | Claude Code Customization and Extension | Analyzing … to choose | tradeoff |
| 4.1 | Evaluation Design | Constructing | direct |
| 4.2 | Failure-Mode Diagnosis | Analyzing | symptom |
| 5.1 | Generation Mechanics and Model Options | Applying | direct / knowledge |
| 5.2 | Model Tier Selection and Release Planning | Evaluating | tradeoff |
| 5.3 | Cost Diagnosis and Optimization | Analyzing | symptom |
| 6.1 | Context Management for Long-Running Sessions | Analyzing | symptom |
| 6.2 | Prompt Revision | Revising | direct / symptom |
| 6.3 | Structured Output and Defensive Parsing | Applying | direct |
| 6.4 | Grounding and Source Citation | Constructing | direct |
| 7.1 | Prompt Injection and Jailbreak Defense | Analyzing | symptom |
| 7.2 | Deterministic Guardrails and Least Privilege | Applying | direct |
| 7.3 | API Key and Credential Handling | Handling | direct / knowledge |
| 8.1 | Tool Design and Response Shaping | Implementing | direct / symptom |
| 8.2 | MCP Server Development and Integration | Building | direct / knowledge |
| 8.3 | Capability Mechanism Selection | Evaluating | tradeoff |

The pattern column is a starting point for the plan (step 4), not a rule. "symptom" items show an artifact and an observed failure and ask for the fix; "tradeoff" items give competing constraints and ask for the best fit; "direct" items ask for the correct construction; "knowledge" items turn on an exact fact.

## 3. Cross-domain principles

These run through the guide's skill descriptions and the rationales of its three sample questions. Use them to decide which answer is best, and to design wrong options that a competent developer could plausibly choose.

| # | Principle | Basis |
|---|---|---|
| P1 | **Fix the cause, not the symptom.** The right change removes the defect that produced the failure. A change that only makes the failure rarer (a larger limit, a longer lifetime, more retries) is wrong when the cause is identifiable. | [S01] 4.2 ("a recovery that addresses the cause rather than the symptom"); samples 1, 2 |
| P2 | **Detect, do not mask.** A failure that is reported as success is worse than a visible failure. Do not hide a defect by changing the mode of operation (for example, dropping streaming) or by retrying until it looks right. | [S01] sample 1 (C, D) |
| P3 | **Classify before you react.** Deterministic conditions (a stop at the output limit, an invalid request) are not transient failures; only transient failures (rate limits, overload, timeouts) are retried, with backoff and a limit. | [S01] 2.4, sample 1 (D) |
| P4 | **Put guidance where the model reads it at the decision point.** Tool behavior belongs in the tool's description and schema; a general system-prompt rule is weaker. | [S01] 8.1, sample 3 (A) |
| P5 | **Respect the stated constraint.** When the question says "without changing the model's behavior", "at least cost", or "within the timeline", an option that violates it is wrong even if it helps the main goal. | [S01] sample 2 (C, D); 5.2 ("binding constraints") |
| P6 | **Do not widen the surface to cover a missing input.** Adding a broader tool, a broader permission, or a more lenient parser to make a failure disappear creates new risks and hides the missing-input case. | [S01] sample 3 (D); 7.2, 7.3 |
| P7 | **Enforce in code what must always happen.** Required or forbidden actions are enforced deterministically (hooks, permissions, validation), not left to the model's discretion or a prompt instruction. | [S01] 1.2, 7.2 |
| P8 | **Measure, then keep it measured.** Quality and cost changes are checked against data (usage data, golden sets, regression evaluations, human labels), and the expected impact is quantified. | [S01] 4.1, 5.2, 5.3, 6.2 |

## 4. The guide's sample questions

The 3 sample questions in the guide v1.1 [S01] show the style, but **must not be copied or closely paraphrased**. The table records only the skill and angle of each, so that plans and reviews can avoid the same angle. The 3 sample questions of the old guide (v1.0) and the 3 of the CCDV-P (Professional) exam guide v1.0 (effective November 2026; official PDF supplied by the user, kept in the integration folder's `.cache/docs/2612/`) are recorded too; do not reuse their angles either. The CCDV-P guide is used only for this comparison, not as a source for facts.

| Sample | Skill | Angle (our summary) |
|---|---|---|
| v1.1 Q1 | 2.4 (D2) | Streaming handler treats the first `content_block_stop` as the end and never reads the stop reason; long answers end mid-sentence. Fix: treat `message_stop` as terminal and read the stop reason from `message_delta` |
| v1.1 Q2 | 5.3 (D5) | One cache breakpoint placed after the user's question; almost no cache reads. Fix: layered breakpoints by change cadence (static prefix, then per-customer document) |
| v1.1 Q3 | 8.1 (D8) | `get_order_status(order_id)` is called with the customer's name; description reads "Looks up an order." Fix: rewrite the description and parameter guidance, ask when missing, return a structured error naming the expected format |
| v1.0 Q1 | (old D2) | 10,000 non-urgent documents overnight, cost first; use the Message Batches API |
| v1.0 Q2 | (old D7) | Hidden instructions in a summarized web page; treat page content as untrusted, separate it from instructions, guardrails/hooks |
| v1.0 Q3 | (old D8) | An internal REST API needed by several applications; build an MCP server |
| CCDV-P Q1 | (P D2) | One fallback retry path mixes three stop conditions (rate limits, output-length stops, declined requests) after a model update; cost spike. Fix: branch on the stop condition |
| CCDV-P Q2 | (P D5) | Pairwise LLM-as-judge release gate passes every prompt; low agreement with humans and position bias. First step: randomize order, re-measure agreement, withhold gating |
| CCDV-P Q3 | (P D7) | Support agent with CRM and email tools exfiltrates data via hidden instructions in a ticket despite a system prompt rule. Fix: recipient allowlist or approval, scope CRM access |

**Do not reuse:** the v1.1 Q1 defect as a whole (first `content_block_stop` treated as terminal **and** stop reason never read, in a support web app); the v1.1 Q2 layout (system prompt + tools, then per-customer policy, then question, with one breakpoint at the end); the v1.1 Q3 order-status tool and its name-instead-of-ID failure. Also do not reuse the three CCDV-P set-ups as a whole (one retry path for several failure classes after a model update; a pairwise judge gate with position bias; ticket injection through CRM and email tools). Single facts from these (for example, that `message_stop` is the terminal event) may appear in other angles.

The CCDV-P samples also show the level of detail: they name no identifiers and get their difficulty from separating causes. The CCDV-F v1.1 samples use identifiers, but the answer follows from understanding the mechanism. Neither turns on remembering a name or a value (authoring guide, section 3-2; the user's decision, 2026-12-11).

## 5. Item style (from the v1.1 samples)

This section records what the samples do, for the authoring guide (step 4). [S01]

- **Stem:** one developer or team, one concrete system, the implementation detail that matters (what the handler does with which event, where the breakpoint is, what the description says), and the observed symptom in production terms ("users report…", "usage data shows…", "traces show…"). The stem does not name the defect.
- **Question:** a superlative with a criterion: "most directly fixes the defect", "largest cost reduction without changing the model's behavior", "most reliably corrects the behavior".
- **Options:** four options of similar length (about 25–35 words), each a real technique with a "so that …" clause giving its intended effect. Wrong options are plausible: each helps something nearby (reduces frequency, helps a different cost driver, forces a call) but not the stated cause or constraint.
- **Rationale:** the answer first, then one clause per wrong option saying why it fails (often "reduces how often but does not detect", "cannot help entries that are never matched", "changes behavior").
- Compared with v1.0, the stems carry more implementation detail and the wrong options are no longer obviously wrong (roadmap, section 2-2).

## 6. Guide vs current docs

Differences between the exam guide and the current documentation, collected from the skill files (`ts/<skill>.md`). **The exam answer follows the guide.**
For CHANGED and INVERTED entries, the user decides the policy (step 3 of the roadmap). For EXTENDED and GUIDE-ONLY entries, Claude sets the policy by applying the authoring guide, section 3-2 (no item turns on a name or a value; needed facts go in the stem), and records it as "Set by Claude" (procedure agreed with the user on 2026-12-12). The entries for skills 2.1 and 2.4 were decided by the user on 2026-12-11. The user's decisions are also recorded in Japanese in the roadmap.

Tags: EXTENDED (the docs add detail the guide does not mention; the guide's statements stay true), CHANGED (the docs say something different), INVERTED (the docs say the opposite), GUIDE-ONLY (no direct statement in the docs).

| ID | Skill | Tag | Guide | Current docs | Answer changes? | Policy |
|---|---|---|---|---|---|---|
| G-1.1-a | 1.1 | GUIDE-ONLY | "Workflow or an agentic architecture" | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** items use the S87 distinction as a property (is the path predefined in code, or does the model decide its next step?); the stem describes the behavior; no answer depends on whether a pattern is labelled a workflow or an agent, and the `Workflow` tool is not used as an option. |
| G-1.1-b | 1.1 | GUIDE-ONLY | "Business requirements, error tolerance, and audit constraints" | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** the stem states each constraint concretely (what must be approved, what must be recorded, what a failure costs, whether runs must follow the same steps); the answer follows from the mechanism; no item depends on a named compliance framework or a certification label. |
| G-1.1-c | 1.1 | EXTENDED | Execution-environment options | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** the stem states which constraint decides (for example, "does not want to build or operate the loop" vs "must control the loop's code"), so only one option meets it; a self-hosted sandbox may be a correct answer only when the stem makes tools-on-own-infrastructure the requirement; self-hosted Claude Managed Agents is not used as a correct answer; no item depends on knowing which variants exist. |
| G-1.1-d | 1.1 | EXTENDED, beta and platform-dependent | Managed Agents | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** items use the stable concepts (Anthropic hosts the loop; cloud or self-hosted sandbox; stateful server-side sessions; what you operate in each option); no item hinges on the beta header, a research-preview feature, or a platform-specific difference. |
| G-1.1-e | 1.1 | EXTENDED, version-dependent | Subagent controls | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** items use context isolation, "only the final message returns", parallelism for independent work, token cost growing with agents, and capped spawning / spend as concepts; no item hinges on a default value, an environment-variable name, a version, or whether subagents run in the foreground by default. |
| G-1.1-f | 1.1 | EXTENDED, date-dependent | Figures in articles and docs | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** no item requires recalling a figure; items use the direction (multi-agent systems use many more tokens and need high-value tasks; token cost dominates container cost); a stem gives numbers when the answer needs them. |
| G-1.1-g | 1.1 | EXTENDED | Framework vs direct API advice | See `ts/1.1.md` | See `ts/1.1.md` | **Set by Claude 2026-12-12.** no item asks for a general preference between a framework and the raw API; the stem states the requirement that decides (custom loop control, built-in tools and sessions, no infrastructure to operate), and the answer follows from it. |
| G-1.2-a | 1.2 | GUIDE-ONLY | "Custom agent loops and harnesses" | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** the stem states which harness the system uses (SDK options, or the team's own loop on the Messages API); loop items use the stable contract (tool calls → results → repeat until no tool calls; stopping conditions; required actions in the dispatcher); Managed Agents is left to 1.1 / 2.2. |
| G-1.2-b | 1.2 | EXTENDED, SDK-language-dependent | Python vs TypeScript names and availability | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** items use events available in both SDKs (`PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `UserPromptSubmit`, `Stop`, `SubagentStart` / `SubagentStop`, `PreCompact`) unless the stem names TypeScript; a stem that shows code uses one language consistently; no item turns on the spelling difference between the languages or on which events are TypeScript-only. |
| G-1.2-c | 1.2 | EXTENDED, version-dependent | Hook and loop behavior by version | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** no item hinges on a version or on pre-change behavior; items use the current concepts (fail-open by default, a way to make a guard block on failure, a deny holds in every mode); stems show only `permissionDecision`-style output, never the deprecated fields. |
| G-1.2-d | 1.2 | EXTENDED | Exit-code conventions for shell-command hooks | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** no item turns on the exit-code number alone; when a shell hook's exit code matters, the stem states the convention or shows the observed effect ("the hook logged a failure and the command ran"), and the answer turns on the concept (a failing hook does not block unless built to); SDK-centered items prefer callback outputs. |
| G-1.2-e | 1.2 | EXTENDED | Limits of "deterministic" enforcement | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** a correct "hook" answer must name the right event and cover the stated route; distractors may use the documented limits (wrong event, tool-name-only matcher, fail-open guard) when the stem gives the facts that expose them; no item hinges on the block-cap number, a timeout value, or the `if` subcommand rules; model-judged hooks are never the answer to a "must always / never" requirement. |
| G-1.2-f | 1.2 | EXTENDED | Permission evaluation details | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** items may use: deny rules and hook denies hold in every mode; allow lists pre-approve and do not restrict; auto-approved calls skip `canUseTool`; `dontAsk` denies what is not pre-approved; `bypassPermissions` only in isolated environments. No item hinges on the step numbering, the list of never-auto-approved calls, mods, plan-mode classifier details, or subagent mode inheritance unless the stem states it. |
| G-1.2-g | 1.2 | EXTENDED | Result subtypes and loop limits | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** items use "success vs a limit hit vs an execution error" and "check the subtype before reading the result"; the stem shows any subtype string it relies on; no item hinges on the full subtype list, the turn-counting rule, or the headroom behavior. |
| G-1.2-h | 1.2 | EXTENDED, version-dependent | Subagent definition details | See `ts/1.2.md` | See `ts/1.2.md` | **Set by Claude 2026-12-12.** items use `description` (routing), `prompt` (its system prompt), `tools` (omitted = inherits all; listed ≠ pre-approved), `model`, and "only the Agent tool's prompt is passed"; no item hinges on a TypeScript-only or version-gated field, the alias list, a default, or foreground / background behavior. |
| G-1.3-a | 1.3 | GUIDE-ONLY | The four "design patterns" and "subagent isolation" | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** options describe the concrete change, never a pattern label alone; "subagent isolation" means context isolation unless the stem shows parallel agents editing one checkout; no answer turns on the `isolation` field name |
| G-1.3-b | 1.3 | GUIDE-ONLY | "Memory" | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** the stem says what must persist and across which boundary; the answer is "write it outside the conversation and read it at the boundary" in the form the stem's harness supports; no item hinges on auto memory limits, the memory tool type string, or which product offers which feature |
| G-1.3-c | 1.3 | CHANGED | Context exhaustion and subagents as context protection (Claude Code best-practices page lists both as outdated advice; Claude Code's default auto-compact window on 1M models is 400K) | See `ts/1.3.md` | See `ts/1.3.md` | **Decided 2026-12-13.** context-window and isolation answers are correct only when the stem shows the defect they fix, with token figures in the stem; no item presents running out of the window as the usual failure or subagents as the default fix for a full window; on Claude Code with a 1M-window model, prefer compaction, clearing, or a fresh session to delegation for context alone; no item hinges on the auto-compact default (400K) |
| G-1.3-d | 1.3 | EXTENDED, beta and model-dependent | API context-management features | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** items use the concepts (summarize older history, clear old tool results, persist notes outside the window, clearing loses detail and invalidates the cache); no beta header, strategy type string, default threshold, or model list; deprecated `compaction_control` is never correct |
| G-1.3-e | 1.3 | EXTENDED, version-dependent | What survives compaction in a harness | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** items use "instructions given only in conversation may not survive compaction; persistent rules go in a file re-injected every request"; the stem shows any compaction event it relies on; no survival list, file count, or version |
| G-1.3-f | 1.3 | EXTENDED | Loop-termination controls | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** items use "cap iterations and retries; make errors actionable; define done with a check; a limit hit is not success"; the stem shows any subtype or stop reason it relies on; no default, `pause_turn`, `/goal`, or partial-output marking; building the `Stop` hook is 1.2 |
| G-1.3-g | 1.3 | EXTENDED, date-dependent | Article practices and figures | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** items use the patterns (progress notes plus a feature list plus git; effort-scaling rules; plan saved outside the window; condensed subagent returns); article file names are not options; no figure to recall; the stem gives numbers when needed |
| G-1.3-h | 1.3 | EXTENDED, version-dependent | Forks and default delegation | See `ts/1.3.md` | See `ts/1.3.md` | **Set by Claude 2026-12-13.** follows G-1.1-e and G-1.2-h; a subagent is non-fork unless the stem says otherwise; no item hinges on fork defaults, foreground / background behavior, or which model delegates more |
| G-2.1-a | 2.1 | EXTENDED | "realtime and batch processing" | Batch: 50% of standard prices, most batches within 1 hour, results within 24 hours, `custom_id` to match results [S61] | No | None needed |
| G-2.1-b | 2.1 | EXTENDED | Stop reasons as part of Messages API mechanics | Seven `stop_reason` values, including `pause_turn`, `refusal`, `model_context_window_exceeded` [S52] | No, if an item does not hinge on a value the guide's audience would not be expected to know | **Decided 2026-12-11.** Prefer `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `refusal`; use the others only with the needed facts stated in the stem |
| G-2.1-c | 2.1 | EXTENDED (model-dependent) | No model differences in mechanics | Thinking defaults, accepted `thinking` types, sampling parameters, minimum cacheable length, mid-conversation `system` messages, and image limits vary by model [S58][S60][S50][S53] | Possibly, if an answer depends on one model's behavior | **Decided 2026-12-11.** No answer depends on a model-specific default or limit unless the stem names the model and states the fact |
| G-2.1-d | 2.1 | CHANGED (current models) | Prefill not mentioned | Claude 4.6 and later reject a prefilled final assistant message with 400; use structured outputs, system-prompt instructions, or `output_config.format` [S50][S56] | Yes, for an item whose answer is "prefill the response" | **Decided 2026-12-11.** Prefill is never a correct answer; as a wrong option only when the stem names a current model |
| G-2.4-a | 2.4 | EXTENDED | Error classes: rate limits, overloaded, invalid request, timeout | Also 401/402/403/404/409/413/500; spend-cap 429 (no `retry-after`, `error_code` `enforced_spend_limit_reached`), ramp-limit 429 (`ramp_limit_exceeded`); `x-should-retry` header; `timeout_error` can come with status 500 [S56][S57] | No | **Decided 2026-12-11.** Items may use these details when the stem gives the needed facts |
| G-2.4-b | 2.4 | EXTENDED | Retry and fallback logic | `refusal` is an HTTP 200 with `stop_reason: "refusal"`; fallback retries on a different model (server-side `fallbacks`, beta; SDK middleware; manual) [S03] | No | **Decided 2026-12-11.** Fallback items must say whether the failure is an error or a refusal |
| G-2.4-c | 2.4 | EXTENDED | Multi-format ingestion through the Files API | Files API is out of beta (no beta header needed); `file_id` in `document`, `image`, `container_upload` blocks; files are workspace-scoped [S54] | No | **Decided 2026-12-11.** No item whose answer is "add the `files-api-2025-04-14` beta header" |
| G-2.2-a | 2.2 | GUIDE-ONLY | "Different surfaces" | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** an item names the surface in the stem; the answer turns on where an instruction or piece of data sits on that surface, not on which surface supports which feature. |
| G-2.2-b | 2.2 | EXTENDED, platform-dependent | Feature support by platform | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** no answer depends on remembering the platform feature list; if an item needs a platform gap, the stem states it. |
| G-2.2-c | 2.2 | EXTENDED, model-dependent | Instruction handling by model | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** follow G-2.1-c: no answer depends on a model-specific behavior unless the stem names the model and states the fact. |
| G-2.2-d | 2.2 | EXTENDED, version-dependent | Claude Code instruction loading | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** 2.2 uses only the stable facts (CLAUDE.md is a user message and not enforced; append vs replace); version-specific loading rules are left to 3.1 / 2.3, and only with the facts stated in the stem. |
| G-2.2-e | 2.2 | EXTENDED | Data-handling eligibility | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** items turn on the mechanism (what is sent, what is stored server-side, what a schema exposes), not on recalling an eligibility label; a label is given in the stem when needed. |
| G-2.2-f | 2.2 | EXTENDED, beta | Managed Agents session details | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** use the stable concepts (stateful server-side sessions, history and tool results reach the service, overrides replace in full, unpinned sessions use the latest version); no item hinges on a beta field name or a limit. |
| G-2.2-g | 2.2 | EXTENDED, SDK-language-dependent | Agent SDK session options | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** items use continue / resume / fork, local session files, and fresh sessions with passed-in results; they do not hinge on a language-specific option name or a version. |
| G-2.2-h | 2.2 | EXTENDED | Schema limits | See `ts/2.2.md` | See `ts/2.2.md` | **Set by Claude 2026-12-12.** items may use the behavior (value constraints are not enforced by decoding; only listed keys; required first); no item hinges on a numeric limit or on the exact list of supported keywords. |
| G-2.3-a | 2.3 | EXTENDED, version-dependent | CLAUDE.md loading | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** items use the stable facts (four scopes, load order, concatenation, on-demand subdirectories, imports relative to the importing file, `CLAUDE.local.md` personal, guidance not enforcement); no answer depends on a version-specific loading rule, a size limit, or `AGENTS.md` handling unless the stem states it. |
| G-2.3-b | 2.3 | EXTENDED, version-dependent | Settings precedence details | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** items use the five-level order, list merging, and "managed cannot be overridden"; no item hinges on an exception key, a model-list key's special rule, or a version-specific behavior. |
| G-2.3-c | 2.3 | EXTENDED, version-dependent | Headless runs and workspace trust | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** CI items state the flags the run uses and put what the run needs on the command line or in the workflow (`--allowedTools`, `--permission-mode`, `--settings`, `--mcp-config`); no answer hinges on a `-p` default or on whether committed allow rules apply in an untrusted `-p` run. |
| G-2.3-d | 2.3 | CHANGED for the 4.6 generation and later | Model version pinning | See `ts/2.3.md` | See `ts/2.3.md` | **Decided 2026-12-12.** the correct answer is "configure an explicit model ID rather than something that moves, and change it deliberately"; the stem states whether the configured name is an alias; no item presents a 4.6-or-later dateless ID as a floating alias; no item depends on what a Claude Code alias (`sonnet`, `opus`) resolves to (no ledger page covers it). |
| G-2.3-e | 2.3 | EXTENDED, model- and date-dependent | Which models are deprecated or retired | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** no item requires knowing a model's status or date; the stem states the status ("a deprecation notice lists a retirement date of …"); items use the lifecycle concepts (deprecated still works, retired fails with 404 on the Claude API, at least 60 days' notice, test before the date). |
| G-2.3-f | 2.3 | GUIDE-ONLY | Prompt versioning | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** prompt-versioning items use only these ideas (prompts and agent configuration kept under version control or as versioned agents, production pinned to a tested version, regression evals on each prompt or model change); no answer depends on a specific tool, file layout, or naming scheme for prompt versions. |
| G-2.3-g | 2.3 | EXTENDED, version-dependent | Plugin dependency syntax | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** items use the concepts (no range accepts any release; a range limits updates; ranges must overlap; constraints resolve against tags; other marketplaces are blocked by default); the stem explains a range if the answer depends on its meaning; no item hinges on the tag format or a version requirement. |
| G-2.3-h | 2.3 | EXTENDED | GitHub Actions details | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** items use the concepts (secrets never committed, tools granted narrowly through `claude_args` or `settings`, an automation prompt has no tools until granted, CLAUDE.md read on every run); no item hinges on an input name or the beta migration mapping. |
| G-2.3-i | 2.3 | EXTENDED | API version as configuration | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** an API-version change may appear as a configuration artifact only when the stem states what it changes; no item hinges on the version string (follows G-2.1-c for model-dependent parameters). |
| G-2.3-j | 2.3 | GUIDE-ONLY | "Each environment" | See `ts/2.3.md` | See `ts/2.3.md` | **Set by Claude 2026-12-12.** the stem names the environments involved; items use the stable facts (user and local files stay on one machine; committed files reach every clone; managed settings reach deployed machines; a CI runner has a fresh checkout); cloud-session specifics only when the stem states them. |
