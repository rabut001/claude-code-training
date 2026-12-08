# CCAR-F まとめ資料：試験全体

CCAR-F のまとめ資料のうち、分野をまたぐ内容です（`docs/tasks/claude-001-ccar-f-roadmap.md` の工程2）。
TS ごとの内容は `d1.md`〜`d5.md` にあります。書き方の決まりは `d1.md` の冒頭と同じです。日本語で書くのは、この冒頭の説明だけで、それ以外はすべて英語です（根拠は `[S01]` などの資料の番号）。

- 状態：通し運転の範囲（S3 × D1、TS 1.2・1.3）と、試作2の範囲（S2 × D3、TS 3.1・3.2）、バッチ b01 の範囲（S4 の設定、1.3）、バッチ b03 の準備（S1 の設定、1.4）、バッチ b04 の準備（S1・S4 の症状、1.5）、バッチ b05 の準備（S3・S4 の症状、1.6）、バッチ b06 の準備（S4 の症状、1.7）に必要な部分だけを書いた。ほかの部分は本番で書き足す
- verified：2026-12-08

## 1. Exam format

From the exam guide v1.1 [S01]:

- 60 items, multiple-choice and multiple-response; each item states how many responses to select.
- 4 scenarios are drawn at random from a bank of 6; each scenario frames a set of questions.
- 120 minutes. Scaled score 100–1,000; passing score 720. The score report also gives percent correct by domain.
- Domains and weights: D1 27%, D2 18%, D3 20%, D4 20%, D5 15%.
- Items are written against the task statements in section 6 of the guide, and are "grounded in realistic scenarios drawn from actual customer use cases".

## 2. Scenarios

Each item belongs to one scenario, and its domain must be one of that scenario's primary domains [S01]. The descriptions in the app (`data/exams/ccar-f.json`) are written in our own words.

| Scenario | Primary domains | TS that can be placed here |
|---|---|---|
| S1 Customer Support Resolution Agent | D1, D2, D5 | 1.1, 1.4, 1.5, 2.1, 2.2, 2.3, 5.1, 5.2 |
| S2 Code Generation with Claude Code | D3, D5 | 3.1, 3.2, 3.3, 3.4, 3.5, 5.4 |
| S3 Multi-Agent Research System | D1, D2, D5 | 1.1, 1.2, 1.3, 1.6, 2.1, 2.2, 2.3, 5.1, 5.3, 5.4, 5.6 |
| S4 Developer Productivity with Claude | D1, D2, D3 | 1.1, 1.3, 1.5, 1.6, 1.7, 2.1, 2.3, 2.4, 2.5, 3.1, 3.2, 3.4, 3.5 |
| S5 Claude Code for Continuous Integration | D3, D4 | 3.1, 3.6, 4.1, 4.2, 4.4, 4.5, 4.6 |
| S6 Structured Data Extraction | D4, D5 | 4.2, 4.3, 4.4, 4.5, 5.5 |

### S1 Customer Support Resolution Agent — the fixed setting

Facts the guide gives about this scenario, which every S1 item must stay consistent with [S01]:

- You are building a customer support resolution agent with the Claude Agent SDK.
- The agent handles high-ambiguity requests such as returns, billing disputes, and account issues.
- It reaches the backend systems through custom MCP tools: `get_customer`, `lookup_order`, `process_refund`, and `escalate_to_human`.
- The target is 80%+ first-contact resolution while knowing when to escalate.

Items may add details (policies, amounts, logs, rates), but must stay inside this agent. Keep the four tool names as given above; call them by these bare names in prose (see G-1.4-d).

### S1 — symptoms and the TS they point to

Only the rows for batch b03 (1.4) and the preparation of b04 (1.5) are filled in.

| Symptom | TS |
|---|---|
| The agent sometimes runs `lookup_order` or `process_refund` before `get_customer` has verified the customer | 1.4 (the angle of sample Q1 — do not reuse as is) |
| Prompt wording about a required step has been strengthened, and the step is still skipped now and then | 1.4 |
| Human agents who receive escalations have to re-ask the customer for details | 1.4 (structured handoff summary) |
| A message raising several issues gets only one of them resolved | 1.4 (decompose, investigate, synthesize) |
| Refunds above a policy limit (for example $500) are sometimes processed although the prompt says to escalate them | 1.5 (`PreToolUse` hook that blocks the call and redirects to `escalate_to_human`; not the ordering angle of sample Q1) |
| Tools backed by different systems return dates or statuses in different formats, and the agent misreads them | 1.5 (`PostToolUse` hook that normalizes the results) |

### S2 Code Generation with Claude Code — the fixed setting

Facts the guide gives about this scenario [S01]:

- A team uses Claude Code to accelerate development: code generation, refactoring, debugging, and documentation.
- It integrates Claude Code into its workflow with custom slash commands and CLAUDE.md configurations, and decides when to use plan mode and when to execute directly.

Items may add details (repository layout, team size, packages), but must stay inside Claude Code used by a development team.

### S2 — symptoms and the TS they point to

Only the rows for pilot 2 (3.1, 3.2) are filled in.

| Symptom | TS |
|---|---|
| A teammate does not get conventions that others get | 3.1 |
| Packages need different subsets of shared standards; one large CLAUDE.md holds all of them | 3.1 |
| A team command must be available to everyone who clones the repo | 3.2 (the angle of sample Q4) |
| After an analysis skill runs, the session is full of what it read | 3.2 |
| One developer wants to change a team skill for themselves | 3.2 |

### S3 Multi-Agent Research System — the fixed setting

Facts the guide gives about this scenario, which every S3 item must stay consistent with [S01]:

- Built with the Claude Agent SDK.
- A coordinator agent delegates to specialized subagents: one searches the web, one analyzes documents, one synthesizes findings, and one generates reports.
- The system researches topics and produces comprehensive, cited reports.

Items may add details (topics, numbers, logs), but must not contradict these. Keep the four subagent roles as named above.

### S3 — symptoms and the TS they point to

Only the rows for the pilot (1.2, 1.3) and the preparation of b05 (1.6) are filled in. Other rows are added when those TS are written.

| Symptom | TS |
|---|---|
| Subagents return overlapping findings | 1.2 |
| Simple questions run the full pipeline and cost as much as broad ones | 1.2 |
| Gaps in the synthesized report are never followed up | 1.2 |
| Subagents exchange results directly; errors are handled inconsistently | 1.2 |
| The report covers only part of the topic although every subagent succeeded | 1.2 (the angle of sample Q7) |
| The synthesis subagent ignores findings returned earlier | 1.3 |
| Citations are lost between agents | 1.3 (also 5.6) |
| Independent subagents are launched one per turn | 1.3 |
| The coordinator has subagent definitions but picks the wrong one, or none (vague or overlapping `description`) | 1.3 (do not use `allowedTools` as the cause; G-1.3-b) |
| Subagents follow a rigid script that does not fit the material | 1.3 |
| Open-ended questions follow a research plan fixed at the start; a factor that early findings point to is never pursued | 1.6 (adaptive plan that generates subtasks from findings; not the gap-check loop or narrow decomposition of 1.2) |
| A recurring, well-defined report type runs through the fully dynamic research loop; structure and cost vary between runs | 1.6 (fixed prompt chain) |
| Draft reports are checked for several aspects in one step, and one aspect is regularly missed | 1.6 (a chain of focused passes; not a code review, and not the per-file/integration angle of sample Q12) |

### S4 Developer Productivity with Claude — the fixed setting

Facts the guide gives about this scenario, which every S4 item must stay consistent with [S01]:

- You are building developer productivity tools with the Claude Agent SDK.
- The agent helps engineers explore unfamiliar codebases, understand legacy systems, generate boilerplate code, and automate repetitive tasks.
- It uses the built-in tools (Read, Write, Bash, Grep, Glob) and integrates with MCP servers.

Items may add details (subagents the tool defines, languages, repository size, session IDs), but must stay inside a tool built on the Agent SDK. Questions about configuring Claude Code itself (CLAUDE.md, slash commands, plan mode) also fit S4 when the TS is in D3.

### S4 — symptoms and the TS they point to

Only the rows for batch b01 (1.3), the preparation of b04 (1.5), the preparation of b05 (1.6), and the preparation of b06 (1.7) are filled in.

| Symptom | TS |
|---|---|
| An engineer wants to try two approaches from the same long analysis, independently, and keep the analysis | 1.3 (fork the session; keep 1.7 items off this angle) |
| A subagent meant only to read code changes files | 1.3 (restrict the subagent's `tools` in its `AgentDefinition`) |
| A team rule about tool calls (for example, no writes to a protected path or no destructive commands) must always hold, and prompt instructions still miss it | 1.5 (`PreToolUse` hook that inspects `tool_input` and denies) |
| MCP servers the team does not control return timestamps or status codes in different formats, and the agent mixes them up | 1.5 (`PostToolUse` hook that normalizes the results) |
| Asked to add tests across an unfamiliar legacy codebase, the tool works file by file in directory order and spends its budget on low-impact code | 1.6 (map the structure, identify high-impact areas, then a prioritized plan) |
| The tool keeps its original plan after discovering a dependency that changes what should come first | 1.6 (the plan adapts as dependencies are discovered) |
| A repetitive, well-specified task runs as open-ended exploration and gives a different result structure each time | 1.6 (fixed sequence of steps; not `/batch` or the `Workflow` tool, G-1.6-c) |
| A resumed session acts on files that teammates changed after it read them | 1.7 (tell the resumed session which files changed, for targeted re-analysis) |
| A session is resumed after large changes to most of the files it analyzed, and its answers no longer match the code | 1.7 (start a new session with a structured summary instead of resuming with stale tool results) |
| Nothing has changed since an analysis, and the tool starts a new session and re-reads everything for a follow-up | 1.7 (resume the session) |
| Several investigations run in one repository, and "continue the most recent session" sometimes picks the wrong one | 1.7 (store each `session_id` and resume by ID; in the CLI, name sessions and resume by name — pending G-1.7-a) |
| A long run ends with `error_max_turns`, and the tool starts over and loses the analysis | 1.7 (take `session_id` from the error result and resume with a higher limit) |
| Branches are to be forked from a baseline analysis that predates a large refactor | 1.7 (rebuild or update the baseline before forking; not the fork mechanics of 1.3-006) |

## 3. Cross-domain principles

These run through the guide's objectives and the explanations of its sample questions. Use them to decide which answer is best, and to design wrong options that a competent engineer could plausibly choose.

| # | Principle | Basis |
|---|---|---|
| P1 | **Guarantees belong in code; judgment belongs in prompts.** When a rule must always hold (identity checks before refunds, spending limits), use programmatic enforcement such as hooks or prerequisite gates. Prompt instructions have a non-zero failure rate. When the problem is judgment (when to escalate, output format), improve the prompt. | [S01] 1.4, 1.5, sample Q1, Q3 |
| P2 | **Fix the root cause, at the right size.** Prefer the change that addresses the stated cause with the least added machinery, especially when the question asks for the "first step". Classifiers, routing layers, and new infrastructure are wrong when a description, prompt, or configuration fix addresses the cause. | [S01] sample Q2, Q3, Q11 |
| P3 | **When every component succeeds but the whole fails, look upstream.** A component that did what it was told is not the root cause. | [S01] 1.2, sample Q7 |
| P4 | **Give each agent only what its role needs.** Scope tools per agent; add a narrow cross-role tool for a frequent need rather than full access. | [S01] 2.3, sample Q9 |
| P5 | **Make information explicit and structured.** Subagents do not inherit context; errors should carry their type and what was attempted; findings should keep their sources. Generic or implicit information leads to wrong recovery decisions and lost attribution. | [S01] 1.3, 2.2, 5.3, 5.6, sample Q8 |
| P6 | **Do not hide failures, and do not overreact to them.** Returning empty results as success and stopping the whole workflow on one failure are both wrong. | [S01] 5.3, sample Q8 |
| P7 | **Capacity does not fix structure.** A bigger model, a larger context window, or more retries does not fix attention dilution, missing information, or a bad decomposition. | [S01] 4.4, 4.6, sample Q12 |

## 4. The guide's sample questions

The 12 sample questions in the guide [S01] show the style, but **must not be copied or closely paraphrased**. The table records only which TS and which angle each one uses, so that plans and reviews can avoid the same angle.

| Sample | Scenario | TS | Angle (our summary) |
|---|---|---|---|
| Q1 | S1 | 1.4 | The agent sometimes skips identity verification before an order operation; choose programmatic enforcement |
| Q2 | S1 | 2.1 | Two lookup tools with minimal descriptions are confused; improve the descriptions first |
| Q3 | S1 | 5.2 | First-contact resolution is low because escalation is miscalibrated; explicit criteria with examples |
| Q4 | S2 | 3.2 | Where to put a team-shared slash command |
| Q5 | S2 | 3.4 | A large restructuring task; plan mode first |
| Q6 | S2 | 3.3 | Conventions for test files spread across directories; path-scoped rules |
| Q7 | S3 | 1.2 | Report covers only part of the topic; the coordinator's decomposition is too narrow |
| Q8 | S3 | 5.3 | A search subagent times out; return structured error context |
| Q9 | S3 | 2.3 | Synthesis needs frequent simple fact checks; give it a narrow verification tool |
| Q10 | S5 | 3.6 | A CI job hangs waiting for input; non-interactive flag |
| Q11 | S5 | 4.5 | Whether to move two workflows to the batch API |
| Q12 | S5 | 4.6 | A large single-pass review is inconsistent; split into per-file and integration passes |

## 5. Guide vs current docs

Differences between the exam guide and the current documentation, collected from `d1.md` to `d5.md`. **The exam answer follows the guide.**
For CHANGED and INVERTED entries whose handling in questions needs a decision, the user decides the policy (step 3 of the roadmap). The decisions are also recorded in Japanese in `docs/tasks/claude-001-ccar-f-roadmap.md`.

| ID | TS | Tag | Guide | Current docs | Answer changes? | Policy |
|---|---|---|---|---|---|---|
| G-1.1-a | 1.1 | EXTENDED | The loop distinguishes `"tool_use"` from `"end_turn"` | Seven `stop_reason` values; the canonical loop continues on `"tool_use"` and exits on any other value; `pause_turn` (server tools) needs a re-send [S53][S58] | No, if the choice is between `"tool_use"` and `"end_turn"` | None needed (do not test it). No option whose correctness depends on other stop reasons, or on "while `== "tool_use"`" vs "until `== "end_turn"`" |
| G-1.1-b | 1.1 | CHANGED | Candidates implement the loop's control flow; the appendix lists "agentic loops, stop_reason handling" under the Agent SDK, and S1/S3/S4 use the Agent SDK | The Agent SDK runs the loop itself and returns control only at the end (`ResultMessage`); the client SDKs' tool runner can also drive it [S31][S52][S30] | No for the concepts; the stem's framing can be wrong | **Decided 2026-12-08 (user adopted the proposal):** when an item needs code that checks `stop_reason` and appends tool results, say the component calls the Claude API directly, or describe "the agent's loop" without naming the layer. Do not claim `query()` requires the developer to write the loop |
| G-1.1-d | 1.1 | EXTENDED | Tool results are appended to the history | Ordering rules for `tool_result` blocks (400 errors), empty `end_turn` responses after text added to tool results [S52][S58] | No | None needed (do not test it) |
| G-1.2-a | 1.2 | EXTENDED | Route all communication through the coordinator | Also suggests that subagents store outputs externally and return lightweight references [S81] | No | None needed (follow the guide) |
| G-1.2-b | 1.2 | EXTENDED | — | SDK subagents run in the background by default [S32] | No | None needed (do not test it) |
| G-1.3-a | 1.3 | CHANGED | The spawning tool is the **Task** tool | The tool is named **`Agent`** (still `Task` in the `system:init` list) [S32][S21] | Only when an option names the tool | **Name both** (decided 2026-12-07). When a stem or option names the tool, write "the Task tool (named `Agent` in current versions of the Agent SDK)" on first mention; after that, "the Task tool" is enough. When an `allowedTools` value is written, use `"Task"`, adding "(`"Agent"` in current versions)" where needed |
| G-1.3-b | 1.3 | CHANGED | `allowedTools` must include `"Task"` for the coordinator to invoke subagents | `allowedTools` holds allow rules that auto-approve calls; unlisted tools remain available; availability is set by `tools` / `disallowedTools` [S35]. Launching a subagent does not itself prompt for permission [S21] | Possibly: adding the spawning tool to `allowedTools` may not be what makes a coordinator delegate | **Avoid the angle entirely** (decided 2026-12-07): no question or correct option in which including the spawning tool in `allowedTools` decides the answer |
| G-1.3-c | 1.3 | EXTENDED | — | Fork subagent type, nested subagents, concurrency and spend limits [S32] | No | None needed (do not test it) |
| G-1.4-b | 1.4 | EXTENDED | Hooks and prerequisite gates give deterministic compliance | A `PreToolUse` callback that throws or returns nothing lets the call proceed unless `onFailure: "block"`; a timeout blocks; `prompt` / `agent` hook handlers let a model decide [S34][S20][S15] | No | None needed (do not test it). No option whose correctness depends on `onFailure`, hook timeouts, or hook handler types |
| G-1.4-c | 1.4 | EXTENDED | Enforcement by hooks and prerequisite gates | Also `canUseTool`, allow/deny/ask rules, permission modes, TypeScript-only `permission_policy`, `"ask"` / `"defer"` decisions, tool-handler error results [S35][S36][S20] | No | None needed (do not test them as the answer). Only as knowledge distractors whose behavior is verified in [S35] or [S36] |
| G-1.4-d | 1.4 | EXTENDED | Tools named `get_customer`, `process_refund`, … | Custom MCP tools are `mcp__<server>__<tool>` in hook matchers and allow rules; a bare `"process_refund"` matcher matches nothing [S36][S20] | No, unless an option shows a literal matcher | None needed (do not test it). Bare names in prose; no literal matcher or rule string in options (if unavoidable, the full form with the server key named in the stem) |
| G-1.5-b | 1.5 | EXTENDED | `PostToolUse` hooks transform tool results before the model processes them | `updatedToolOutput` replaces the output (built-in and MCP tools); older `updatedMCPToolOutput` (MCP only); `additionalContext` only appends; top-level `decision: "block"` leaves the original visible; the replacement must match the tool's output shape [S34][S20][S40] | No | None needed (do not test it). If a field name must appear, use `updatedToolOutput`; no distractor whose wrongness depends on `updatedMCPToolOutput`, the output-shape rule, or `additionalContext` vs replacement alone |
| G-1.5-c | 1.5 | EXTENDED | Interception hooks block and redirect to alternative workflows (human escalation) | No redirect field or decision; `permissionDecision` is `allow` / `deny` / `ask` / `defer`; the deny reason is shown to Claude; human approval via hooks is a documented use [S34][S20][S40] | No | None needed (do not test the mechanism). Describe the answer as "block the call and route the case to human escalation"; no invented redirect field; no `"ask"` / `"defer"` as a wrong option (G-1.4-c) |
| G-1.5-d | 1.5 | EXTENDED | — | `PostToolUse` runs after successful calls; failures go to `PostToolUseFailure` (`additionalContext` only); a failed or timed-out `PostToolUse` callback leaves Claude reading the original output; fires concurrently for parallel calls [S20][S34][S40] | No | None needed (do not test it). No items on normalizing error results or on a failing normalization hook |
| G-1.6-a | 1.6 | EXTENDED | Two patterns: prompt chaining vs dynamic adaptive decomposition | Five workflows (prompt chaining with gates, routing, parallelization as sectioning/voting, orchestrator-workers, evaluator-optimizer) plus agents [S80][S81] | No | None needed (do not test the taxonomy). Use the guide's terms; no option whose correctness depends on naming routing, sectioning, voting, evaluator-optimizer, or gates |
| G-1.6-b | 1.6 | EXTENDED | Per-file passes then an integration pass, as prompt chaining in sequential steps; chaining for multi-aspect reviews | In S80's terms, independent per-file passes are sectioning (parallelizable) and the integration pass a chain step; multi-consideration tasks under parallelization; patterns combine [S80] | Only if an option sets chaining against parallel sectioning, or makes sequential vs parallel passes decisive | None needed (do not test it). Never offer chaining and parallelization as competing options; no option wrong only because it runs independent passes in parallel |
| G-1.6-c | 1.6 | EXTENDED | — | `/batch`, chained subagents, the `Workflow` tool ("dynamic workflows": a script orchestrating many subagents), `/deep-research`, task-tracking tools, plan mode and Explore/Plan subagents [S12][S13][S15][S21][S32][S22] | No | None needed (do not test them). Do not write "dynamic workflow" in items (say "dynamic decomposition" / "adaptive investigation plan"); none of these features as the answer; plan mode and Explore belong to 3.4 |
| G-1.7-a | 1.7 | CHANGED | Named session resumption with `--resume <session-name>`; 1.7 is placed only in S4, a tool built with the Agent SDK | `claude --resume <name>` works in the CLI [S16][S23]; the SDK `resume` option takes a session ID, and names exist there only as titles (`rename_session()`, `custom_title`) [S40][S33] | Yes, if an SDK-framed item expects a name to be passed to `resume` | **Undecided (user).** Proposal: allow S4 items on named resumption to show engineers using Claude Code itself (`claude -n`, `claude --resume <name>`) as an exception to the S4 setting; in SDK-framed items, `resume` always receives a session ID (a tool that offers names maps them to IDs); no option whose correctness depends on whether the SDK accepts a name |
| G-1.7-b | 1.7 | EXTENDED | — | Generated titles resolve as names, default display names do not, ambiguous names open the picker; `--continue` skips SDK and `-p` sessions; `--session-id`, `--from-pr`, `resume_session_at`, `session_store`; flags not restored on resume [S23][S16][S40] | No | None needed (do not test them). Named resumption is `-n` / `/rename` plus `--resume <name>` |
| G-1.7-c | 1.7 | EXTENDED | `fork_session`, listed under Claude Code | Python option `fork_session=True` (with `resume`), TypeScript `forkSession: true`, CLI `--fork-session` (with `--resume` / `--continue`), Python `fork_session()` function, `/branch`, `/fork` [S33][S40][S16][S12] | No | None needed. Use the identifier of the item's layer; never `fork_session` as a CLI flag; do not test the function, `/branch`, or `/fork` |
| G-1.7-d | 1.7 | EXTENDED | Forks are independent branches | Forks branch the conversation, not the filesystem; a fork's edits are visible to sessions in the same directory; forks do not include file checkpoints [S33][S40] | Only if forks edit files | None needed (do not test it). Forks in items only read and propose, or each has its own working copy; no correct option implies forks isolate file edits |
| G-1.7-e | 1.7 | EXTENDED | Inform the resumed session of file changes, or start fresh with a summary | `SessionStart` hooks re-run on resume (`source` `"resume"` / `"fork"`) while injected hook text is replayed stale; the Edit tool re-reads changed files; compaction re-reads up to five recent files; resuming after a long break costs more than a fresh session [S20][S21][S24][S23][S15] | No | None needed (do not test them). None of these as the answer to staleness; no `/compact` as a wrong option whose wrongness depends on it not re-reading files |
| G-3.1-a | 3.1 | CHANGED | `/memory` verifies which memory files are loaded | `/memory` lists memory file locations (including files that don't exist yet) and opens them; `/context all` shows the loaded files [S10][S12] | Possibly, for "how do you verify what loaded" | **Undecided (user).** Proposal: avoid the angle. Not used in pilot 2 |
| G-3.1-b | 3.1 | EXTENDED | — | Managed policy CLAUDE.md, `CLAUDE.local.md`, `AGENTS.md`, `claudeMdExcludes`, on-demand loading of subdirectory files [S10] | No | None needed (do not test it) |
| G-3.2-a | 3.2 | CHANGED | `allowed-tools` restricts tool access during a skill | `allowed-tools` pre-approves tools without asking; `disallowed-tools` removes tools [S11] | Yes, for restricting a skill's tools | **Undecided (user).** Proposal: avoid the angle. Not used in pilot 2 |
| G-3.2-b | 3.2 | CHANGED | `argument-hint` prompts for required parameters when invoked without arguments | A hint shown during autocomplete [S11] | Possibly | **Undecided (user).** Proposal: avoid the angle. Not used in pilot 2 |
| G-3.2-c | 3.2 | EXTENDED | — | More skill fields (`disable-model-invocation`, `user-invocable`, `agent`, `background`, `paths`, …); forked skills run in the background by default [S11] | No | None needed. May appear only as knowledge distractors whose role is verified in [S11] |
