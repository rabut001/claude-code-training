# CCAR-P（2026/12/07 以降）まとめ資料：試験全体

CCAR-P（試験ID `ccar-p-2612`）のまとめ資料のうち、分野をまたぐ内容です（`docs/tasks/claude-004-ccar-p-2612-roadmap.md` の工程2）。
スキルごとの内容は `ts/<スキル>.md` にあります。書き方の決まりは `README.md` にあります。日本語で書くのは、この冒頭の説明だけで、それ以外はすべて英語です（根拠は `[S01]` などの資料の番号）。

- 状態：試作の範囲（D3 のスキル 3.2・3.8）に必要な部分を書き、量産で D3 のスキル 3.1 を足した。「7」の差の一覧は、書いたスキルの分だけ
- verified：2026-12-14

## 1. Exam format

From the exam guide v1.1, effective December 7, 2026 [S01]:

- 70 items, of which 60 are scored and 10 are unscored; unscored items are not identified. Scenario-based multiple-choice items; each item states how many responses to select.
- 120 minutes. Scaled score 100–1,000; passing score 720. The score report also gives percent correct by domain. Fee $175; valid for 12 months.
- Domains and weights: D1 18%, D2 13%, D3 21%, D4 17%, D5 16%, D6 7%, D7 8%. Seven domains, 39 skills.
- Items are written against the skills in section 5 of the guide. **There is no fixed scenario bank**: each item carries its own situation.
- The Foundations scope (CCAR-F) is assumed knowledge [S01 §6][S03]. Items may rely on a Foundations fact without explaining it, but the item must still test a Professional skill.
- The intended candidate works daily with the Claude Developer Platform, Agent Skills, Claude Code and the Agent SDK, MCP, and Claude Managed Agents, and knows how the Anthropic API differs from Amazon Bedrock, Google Vertex AI, and Microsoft Foundry. They work in regulated enterprises with data-residency and audit obligations, multi-tenant SaaS, and CI/CD, with retrieval infrastructure, observability and evaluation tooling, and enterprise identity and secrets management [S01 §3]. Industries named: financial services, healthcare, retail, technology, education, government.
- How to prepare [S01 §6] asks candidates to practise **reviewing artifacts produced by others** (architecture diagrams, configuration files, logs and traces, evaluation results, code), "since exam scenarios present such artifacts and expect you to reason from them". Items therefore often show an artifact and ask for a judgement about it.

## 2. Skills

The guide's skills have no numbers; the project numbers them in guide order (roadmap, section 2-1). The verb in each description signals the main item pattern.

| Domain (weight) | Skills |
|---|---|
| D1 Solution Design and Architecture (18%) | 1.1 Task Delegation Between Claude and Humans · 1.2 End-to-End Architecture Evaluation · 1.3 Architectural Pattern Selection · 1.4 Orchestrator and Subagent Decomposition · 1.5 Value-Based Architectural Decisions · 1.6 Deployment Surface and Agent Runtime Selection |
| D2 Claude Models, Prompting, and Context Engineering (13%) | 2.1 Model Tier Selection · 2.2 System Prompt Diagnosis and Revision · 2.3 Prompting Technique Selection · 2.4 Context Composition and Token Economics · 2.5 Cache Breakpoints and Reusable Packaging · 2.6 Reasoning Effort and Context Lifecycle |
| D3 Integration (21%) | 3.1 Least-Privilege Tool Configuration · 3.2 Authentication and Authorization Posture · 3.3 Relieving the Binding Performance Constraint · 3.4 Instrumentation and Monitoring Gaps · 3.5 Retrieval Architecture Selection · 3.6 Connection Mechanism Selection · 3.7 Progressive Discovery vs. Monolithic Context Loading · 3.8 Production Reliability Controls |
| D4 Evaluation, Testing, and Optimization (17%) | 4.1 Evaluation Coverage Gaps · 4.2 Deriving Evaluations from Business Processes · 4.3 LLM-as-Judge Design and Bias · 4.4 Experimental Design for Configuration Comparison · 4.5 Root-Cause Isolation from Logs and Traces · 4.6 Cost and Latency Optimization · 4.7 Model Version Migration |
| D5 Governance, Safety, and Risk Management (16%) | 5.1 Guardrail Placement · 5.2 Prompt Injection Surface and Controls · 5.3 Risk Assessment and Ranking · 5.4 Human-in-the-Loop Checkpoints · 5.5 Architectural Controls for Compliance Obligations · 5.6 Bias Source Identification and Mitigation |
| D6 Stakeholder Communication and Lifecycle Management (7%) | 6.1 Unsupportable Commitments in Requirements and SLAs · 6.2 Architecture Decision Records · 6.3 Operational Handoff Completeness |
| D7 Developer Productivity and Operational Enablement (8%) | 7.1 Packaging and Distributing Claude Code Workflows · 7.2 Agent SDK and Claude Code Configuration · 7.3 Accountability for AI-Generated Code |

Recurring shapes in the descriptions [S01 §5]:

- **"Under stated constraints … and justifying the trade-off"** (1.3, 1.5, 1.6, 2.1, 3.3, 3.5, 3.6, 3.7): the stem states several constraints; one is binding; the answer names the option that satisfies it and accepts a cost elsewhere.
- **"Identifying where … will fail" / "the component that fails first"** (1.2, 1.4): the stem gives an architecture and a load or trust condition; the answer is the weakest point, not a general improvement.
- **"Analyzing … the gap / root cause"** (3.4, 3.8, 4.1, 4.5, 5.1, 5.2): the stem gives evidence (traces, telemetry, an incident); the answer names the missing control or the cause and the fix.
- **"Without …"** (2.2 "without over-constraining legitimate variation", 3.3 "at least cost to the other", 3.8 "without introducing duplicate effects", 4.6 "without violating the stated quality floor", 5.1 "without degrading a stated legitimate use case", 5.4 "without stalling acceptable-risk paths", 6.2 "without overstating certainty"): the answer must meet the main goal **and** the side condition; wrong options usually break the side condition.
- **Artifacts** (6.1 discovery notes and draft SLAs, 6.2 draft ADRs, 6.3 handoff packages, 4.5 logs and traces, 4.6 telemetry, 3.8 error traces and throughput data, 4.7 deprecation timelines and regression results).

## 3. Cross-domain principles

These run through the guide's skill descriptions and the rationales of its three sample questions. Use them to decide which answer is best, and to design wrong options that a competent architect could plausibly choose.

| # | Principle | Basis |
|---|---|---|
| P1 | **Find the binding constraint, then accept its trade-off.** When stated requirements conflict, a hard constraint (a residency obligation backed by attestations, a latency ceiling, a cost ceiling) eliminates options; the right answer satisfies it and names the cost it imposes. An option that claims every requirement is met with no trade-off is suspect when the stem's requirements conflict. | [S01] sample 1 (A, D); 1.5, 1.6, 2.1, 3.3 |
| P2 | **Remove the mechanism, not the frequency.** A change that makes a failure rarer (longer timeouts, fewer retries, a larger limit) is wrong when the stem shows the mechanism that causes it. | [S01] sample 2 (A); 3.8 |
| P3 | **Enforce what must hold outside the model.** Guarantees (no duplicate side effect, no irreversible action without approval, no access beyond scope) come from deterministic controls in code, configuration, or infrastructure — not from a prompt instruction or the model's self-reported confidence. | [S01] sample 2 (D), sample 3 (D); 3.1, 5.1, 5.4, 7.1 |
| P4 | **Gate by reversibility and stakes.** Human approval sits before irreversible or high-stakes actions; reversible, auditable, or deterministically constrained steps run without a gate so that acceptable-risk paths do not stall. Review after execution cannot prevent an irreversible effect. | [S01] sample 3; 1.1, 5.4 |
| P5 | **Match the control to the obligation or risk it addresses.** A control that governs a different property is not a substitute (retention governs how long data is held, not where it is processed; logging detects but does not remove a privilege). | [S01] sample 1 (B); 3.1, 5.5 |
| P6 | **Grant the smallest footprint that does the job.** Remove, scope down, or replace capabilities the workload does not need; short-lived, narrowly scoped credentials over broad standing ones. | [S01] 3.1, 3.2, 7.1 |
| P7 | **Untrusted content is data, not instruction.** Retrieved documents, tool results, MCP server responses, and third-party Skills are treated as data; controls keep them from being followed as instructions. | [S01] 5.2 |
| P8 | **Decide with evidence that can separate the effect.** Evaluations come from the business decision they support, measure the dimension that failed, use enough trials to separate a configuration effect from run-to-run variance, and calibrate judges against human review. | [S01] 4.1–4.4, 4.7 |
| P9 | **Do not promise what the model cannot guarantee.** Requirements, SLAs, and decision records state model behavior as measured and bounded, with residual risk explicit; a commitment the architecture cannot meet is clarified or the architecture changes. | [S01] 6.1, 6.2 |

## 4. The guide's sample questions

The 3 sample questions in the new guide [S01 §7] show the style, but **must not be copied or closely paraphrased**. The table records only the skill and angle of each, so that plans and reviews can avoid the same angle. The 3 sample questions of the old guide [S02 §8] are recorded too; do not reuse their angles either. The samples of the other exams are recorded in `docs/ccar-f/notes/00-exam.md` and `docs/ccdv-f-2612/notes/00-exam.md`; avoid those angles as well.

| Sample | Skill | Angle (our summary) |
|---|---|---|
| New Q1 | 1.6 (D1) | Financial firm, contract analysis: residency inside its cloud provider (with attestations), product wants new features first, platform wants a hosted agent loop. Answer: deploy through the cloud marketplace surface; residency is binding; accept feature lag and owning the runtime and session state |
| New Q2 | 3.8 (D3) | Expense agent calling a payments tool; rate-limit burst; client wrapper retries with backoff; requests that timed out client-side after the payment executed are paid twice. Fix: idempotency key on the payment call |
| New Q3 | 5.4 (D5) | Six-step account-change agent with a human gate before every tool call; hours of delay. Fix: gate only the billing-plan change (immediate charge); constrain the email to the address on file; rely on the audit log to reverse a contact-detail update |
| Old Q1 | (old D3) | Support agent with refund and delete tools that staff never need. Fix: remove the tools (least privilege), not logging or confirmations |
| Old Q2 | (old D2) | Same 8,000-token system prompt and policy on every request. Fix: static content first and prompt caching |
| Old Q3 | (old D4) | RAG returns confident wrong answers after a document refresh; first place to investigate is retrieval/indexing |

**Do not reuse:** the New Q1 three-way conflict (residency with attestations vs newest features vs hosted loop) as a whole; the New Q2 set-up (payment tool, rate-limit burst, client-side timeout after execution, double payment); the New Q3 six-step account-change flow with a gate on every tool call. Do not reuse the three old set-ups as a whole either. Single facts from these (for example, that an idempotency key makes a retried side effect safe, or that zero data retention does not satisfy residency) may appear in other angles, in a different system and with a different decisive detail.

## 5. Item style (from the new samples)

This section records what the samples do, for the authoring guide (step 4). [S01 §7]

- **Stem:** about 80–100 words. One organization or team, one concrete system, the stated requirements or the design choice made, and the observed outcome in production terms ("finance reports…", "traces show…", "approvals now accumulate…"). The stem gives the decisive fact (the timeout happened after the tool executed; the billing change triggers an immediate charge) but does not name the defect or the principle.
- **Question:** asks for the option that meets a stated criterion **and** a side condition: "correctly identifies the constraint that decides the architecture and the trade-off the firm must accept", "most directly resolves the failure without reintroducing it elsewhere", "keeps risk at an acceptable level while removing unnecessary delay".
- **Options:** four options, about 20–30 words; compound options (an action plus its justification or trade-off) are normal at this level. In all three samples the correct option is the longest (Q1 A 28, Q2 B 28, Q3 B 42 words); **our items must not do this** — option length must not reveal the answer (authoring guide).
- Wrong options are plausible and each fails for a nameable reason: it reduces frequency but keeps the mechanism (Q2 A), it relies on model behavior (Q2 D, Q3 D), it uses a control that governs a different property (Q1 B), it assumes a capability is available everywhere (Q1 D), it acts after the irreversible step (Q3 A), or it still delays every case (Q3 C).
- **Rationale:** the answer first with the decisive fact, then one clause per wrong option saying why it fails.
- Compared with the old samples (one-line stems, one obviously wrong option such as "the model weights have silently changed"), the new samples carry several competing requirements and no throwaway options.

## 6. Old guide vs new guide

The old guide [S02] (cover: "Version 1.1 · Effective November 2026"; in force until 2026-12-06) and the new guide [S01] (effective 2026-12-07). The project tells them apart by effective date, because both covers say version 1.1.

| Area | Old guide [S02] | New guide [S01] |
|---|---|---|
| Items | 63; "multiple-choice and multiple-response" | 70 (60 scored, 10 unscored); scenario-based multiple choice; each item states how many to select |
| Domain weights | D1 17, D2 13, D3 19, D4 16, D5 14, D6 14, D7 7 | D1 18, D2 13, D3 21, D4 17, D5 16, D6 7, D7 8 |
| Objectives | Task lists ("Design…", "Apply…"), 38 lines | 39 skills, each with a measurable verb, a stated condition, and often a "without …" side condition |
| Relation to Foundations | Not stated | Foundations scope is assumed knowledge |
| Deployment surfaces | Not named | Anthropic API, Bedrock, Vertex AI, Foundry; agent runtimes incl. Managed Agents (1.6) |
| New emphasis | — | idempotency and duplicate effects (3.8); judge biases (4.3); trials per case vs run-to-run variance (4.4); model deprecation and pinning (4.7); prompt-injection surface incl. MCP responses and third-party Skills (5.2); compliance controls incl. ZDR and tenant isolation (5.5); ADRs and handoff packages (6.2, 6.3); plugins, marketplaces, managed settings, permission modes (7.1, 7.2); accountability for AI-generated code (7.3) |
| Dropped or narrowed | Structured discovery; named regulations (GDPR, HIPAA, FedRAMP); "Design a RAG pipeline with chunking and indexing" | Discovery survives only as discovery notes to review (6.1); regulations become "a stated compliance obligation" (5.5); RAG becomes a choice among retrieval architectures (3.5) |

Consequences for authoring: items should not name a regulation as the deciding fact (state the obligation instead), and D6 has only 13 of 180 items.

## 7. Guide vs current docs

Differences between the exam guide and the current documentation, collected from the skill files (`ts/<skill>.md`). **The exam answer follows the guide.**
For CHANGED and INVERTED entries, the user decides the policy (step 3 of the roadmap). For EXTENDED and GUIDE-ONLY entries, Claude sets the policy by applying the authoring guide, section 3-2 (no item turns on a name or a value; needed facts go in the stem), and records it as "Set by Claude". The user's decisions are also recorded in Japanese in the roadmap.

Tags: EXTENDED (the docs add detail the guide does not mention; the guide's statements stay true), CHANGED (the docs say something different), INVERTED (the docs say the opposite), GUIDE-ONLY (no direct statement in the docs).

| ID | Skill | Tag | Guide | Current docs | Answer changes? | Policy |
|---|---|---|---|---|---|---|
| G-3.1-a | 3.1 | EXTENDED | "Remove, scope down, or replace"; no mechanism named | Subagent tool lists (omitted = inherits all) and deny lists, session allow/deny lists (allow pre-approves only), `dontAsk`, evaluation order, mode inheritance (see `ts/3.1.md`) | No; possibly if an allow list were read as a restriction | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-7.2-b, G-1.2-f and CCAR-F G-2.3-c: correct options describe the effect (remove the tool, give only the read tools, deny an operation); an allow list is never a restriction; the stem states any behavior relied on; no field names, rule syntax, MCP patterns, mode names, or inheritance details. |
| G-3.1-b | 3.1 | EXTENDED, beta | Managed Agents named as a runtime, no policies | Approval policies control when an enabled tool runs; disabling removes it; defaults differ by toolset | No | **Set by Claude 2026-12-14.** Aligns with G-3.2-c: "require approval before each call" vs "remove the tool" in words; approval is never the answer to capability the task does not use (gates are 5.4); no policy names, defaults, or type strings. |
| G-3.1-c | 3.1 | EXTENDED, date-dependent | "Replace with a context-efficient access pattern" | Workflow tools that search or compile, high-signal responses, a server declared only on its subagent; tool search, programmatic tool calling, prompt caching, context editing | Possibly, if on-demand loading competed as the answer | **Set by Claude 2026-12-14.** The answer is a narrower purpose-built tool (or moving a server to the subagent that uses it), reducing reach and context; on-demand loading only as a wrong option in words when the stem shows excess capability (departs from CCAR-F G-2.3-i; consistent with CCDV-F G-8.1-o, which is 3.7 territory here); no other context features, type strings, or thresholds. |
| G-3.1-d | 3.1 | EXTENDED | "Tool connections" | Mounts and egress narrowed to needs, organization MCP server control, MCP annotations untrusted | No | **Set by Claude 2026-12-14.** Mount and egress narrowing may be correct, by effect (aligns with CCDV-F G-7.1-g); organization server control (7.1) only as a wrong option when the excess is inside an approved server; a "read-only" description or annotation is never a control (CCAR-F G-2.1-e). |
| G-3.1-e | 3.1 | GUIDE-ONLY | "Minimal-footprint principles" | The docs use "footprint" only for retention, plugins, token counts | No | **Set by Claude 2026-12-14.** Not a term to recall; stems describe the footprint as reach or context, and the answer reduces the one shown. |
| G-3.1-f | 3.1 | CONFIRMED | Least privilege | "Only the capabilities required for its specific task"; "scope permissions as narrowly as possible" | No | **Set by Claude 2026-12-14.** Used freely; the answer keeps every capability the stem says the task needs; no option claims a prompt, description, or annotation enforces anything (aligns with CCDV-F G-7.2-h, CCAR-F G-2.3-b). |
| G-3.2-a | 3.2 | EXTENDED | No credential types named ("enterprise identity and secrets management") | Key types, workspace/organization scope, expiration, Admin API keys, disable vs delete (see `ts/3.2.md`) | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-7.3-b: "a key for the <name> workspace", never "workspace key"; no option on type names, creation roles, presets, or which key calls which API; a service account only when the stem requires surviving a person leaving or attributing actions to the workload. |
| G-3.2-b | 3.2 | EXTENDED, newly added | None named; P6 prefers short-lived, narrow credentials | Workload identity federation: short-lived tokens from the workload's own identity; a leftover key overrides it; "not a complete security solution" | No | **Decided by the user 2026-12-14 (as proposed; departs from CCDV-F G-7.3-g "not used as an option").** An option may say "short-lived tokens issued from the workload's own identity instead of a stored long-lived key" when the stem says an identity provider issues workload identities and the decisive risk is the static key's lifetime or storage; never the answer when the risk is scope; no item turns on the feature name, lifetimes, precedence, or provider list. |
| G-3.2-c | 3.2 | EXTENDED, beta | Managed Agents named, not vaults | Per-user vaults, credentials never enter the sandbox, egress substitution, trust levels in self-hosted deployments | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-1.1-d, G-7.3-f: concepts in words ("registered outside the agent and injected when it connects", "code sees only a placeholder"); no beta header, type strings, field names, or limits. |
| G-3.2-d | 3.2 | EXTENDED | "Credential exposure" | Security boundary, proxy pattern, mount exclusions, minimal IAM | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-7.3-a/f, G-7.2-g, G-7.1-g: the correct option keeps the credential where the agent cannot read it; no proxy product, variable name, or Docker flag. |
| G-3.2-e | 3.2 | EXTENDED | "Privilege escalation" | MCP authorization: audience binding, no token passthrough, minimal scopes, confused deputy, PKCE, SSRF, URL rules | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-8.2-g, G-8.2-h, G-8.2-p: options state the principle (accept only tokens issued for this server; use its own token upstream; minimal scopes; check access per call); the static-client-ID consent attack, discovery, registration, PKCE, redirects, and SSRF are not tested. |
| G-3.2-f | 3.2 | EXTENDED, platform-dependent | Multi-tenant SaaS; deployment surfaces [S01 §3] | Workspace scoping; AWS IAM per workspace; Google Cloud roles project-wide; one self-hosted deployment per tenant | No | **Set by Claude 2026-12-14.** On the Claude API, follows CCDV-F G-7.3-c (workspaces with keys scoped to each) with tenants or trust levels as the boundary; cloud-platform IAM only as CCDV-F G-2.2-b allows (the stem states the platform's access model); no IAM action names, ARNs, or roles. |
| G-3.2-g | 3.2 | EXTENDED | "The mitigation for each" | Rotation, disable/delete a leaked key, expiration, IP allowlisting (beta), vault rotation | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-7.3-d: the answer closes the exposure path and revokes at the issuer; revocation alone is wrong while the path is open; IP allowlisting only as a wrong option. |
| G-3.2-h | 3.2 | GUIDE-ONLY | "Privilege escalation risks" | The docs use the term only for container capabilities and XSS-to-stdio | No | **Set by Claude 2026-12-14.** The stem shows a principal able to exceed its own grant through an intermediary or shared credential; the answer is a control where the credential is honored, never a prompt (aligns with CCDV-F G-7.2-h, CCAR-F G-2.3-b). |
| G-3.8-a | 3.8 | EXTENDED | "Rate-limit handling" | Short-interval enforcement, ramp limits, spend-cap 429, cache-aware ITPM, workspace limits, per-surface quotas (see `ts/3.8.md`) | No | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-2.4-a: usable when the stem gives the facts; no item turns on a code string, header, tier figure, ramp step, or batch limit. |
| G-3.8-b | 3.8 | EXTENDED | "Retry and backoff" | SDK default retries, `retry-after`, `x-should-retry`, timeouts, resume-not-restart (see `ts/3.8.md`) | Possibly, if an option depends on SDK defaults | **Set by Claude 2026-12-14.** Aligns with CCAR-F G-2.2-f, G-5.3-e and CCDV-F G-1.3-f: the stem states every retry layer; no option depends on a retry count, backoff or timeout value; retrying non-transient errors is wrong. |
| G-3.8-c | 3.8 | GUIDE-ONLY | "Idempotency for side-effecting tools" (and sample 2) | No doc covers tool idempotency | No | **Set by Claude 2026-12-14.** Correct only when the stem shows a real side effect, a repeat of a call that may already have completed, and a guard at the tool or the system it writes to; one key per action; explanations cite only [S01]; never "exactly-once"; sample 2's set-up is not reused. |
| G-3.8-d | 3.8 | EXTENDED | "Fallback routing" (no trigger named) | Model fallback is defined for refusals (HTTP 200); errors are retried with backoff and returned as-is by server-side fallback | Possibly, if fallback were the fix for a transient 429/529 | **Set by Claude 2026-12-14.** Aligns with CCDV-F G-2.4-b: each item says whether the trigger is a refusal or an error; fallback is never the answer to a transient burst; no option depends on the `fallbacks` parameter, beta headers, or refusal categories. |
| G-3.8-e | 3.8 | EXTENDED | Fallback across surfaces (with §3 surface differences) | Global vs regional endpoints and residency, per-provider quotas, no server-side fallback on Bedrock | No | **Set by Claude 2026-12-14.** Cross-surface or cross-region fallback is correct only when the stem says the other path meets the binding constraints; routing outside a stated residency boundary is wrong; no item turns on a surface's feature list, quotas, or endpoint prefixes. |
| G-3.8-f | 3.8 | EXTENDED | "Error traces or throughput data" | Spans, request IDs, rate-limit headers, Usage charts; client tool spans can arrive more than once | Possibly, if a duplicated span were read as a duplicated effect | **Set by Claude 2026-12-14.** Artifacts are inline prose with short backticked fields; no item turns on a span or header name; a system of record in the stem decides whether an effect happened twice; at most one item on telemetry duplicates. |
