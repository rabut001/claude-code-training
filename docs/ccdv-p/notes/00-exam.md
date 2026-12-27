# Claude Certified Developer – Professional（`ccdv-p`）：試験全体のまとめ

- スキルごとの内容は `ts/<スキル>.md`。書き方は `docs/authoring/notes.md`。約15KBまで
- 確かめた日：2026-12-26（試験ガイド Version 1.0。資料の番号は `docs/ccdv-p/sources.md`）
- 下は英語で書く。差の一覧と、スキルごとの方針は置かない

## 1. Exam format

- 70 items: 60 scored and 10 unscored (not identified). 120 minutes, proctored. Pass at a scaled score of 720 on 100–1,000. The score report shows percent correct by domain. [S01]
- Scenario-based multiple-choice and multiple-response items. Each item states how many responses to select. No other format is named. [S01]
- Intended candidate: senior or staff engineers, platform engineers and SREs who **own Claude systems in production**. They are accountable for uptime and quality SLOs, respond to incidents, control spend across applications and tenants, harden agents against adversarial input, and direct fleets of coding agents. Typical environments: healthcare, financial services, government, enterprise SaaS. [S01]
- They work daily with the Messages API, Agent SDK, Managed Agents, Claude Code and MCP, understand how first-party API deployments differ from cloud platforms, and have run at least one tool-using agent in production, not only a chatbot. [S01]
- The scope of Claude Certified Developer – Foundations is assumed knowledge. [S01] [S02]
- How the guide says to prepare: the blueprint, the Foundations guide, official documentation and engineering guidance, operating an agent with tracing, SLIs/SLOs, evaluation gates, guardrails and postmortems, and practice in diagnosing from traces, calibrating a judge, designing fallbacks and backpressure, choosing context policies, modeling cost and latency, red-teaming, and running parallel and unattended coding agents. [S01]

## 2. Domains and skills

Skill numbers are ours, in the guide's order. The word in parentheses is the guide's opening verb for the skill. [S01]

| Domain (weight) | Skills |
|---|---|
| 1 Advanced Agent Architecture and Orchestration (17%) | 1.1 Multi-Agent Orchestration (Evaluating); 1.2 Durable Execution and State Management (Applying); 1.3 Architecture Selection at Scale (Evaluating); 1.4 Context and Memory Architecture (Evaluating) |
| 2 Production Integration, Reliability, and Knowledge Grounding (20%) | 2.1 Reliability Engineering for Claude Services (Evaluating and applying); 2.2 Scale and Throughput Management (Analyzing); 2.3 Production MCP and Change Management (Applying); 2.4 Retrieval and Knowledge Grounding at Scale (Evaluating (and designing, diagnosing)) |
| 3 Observability and Production Monitoring (12%) | 3.1 Telemetry and Instrumentation (Applying); 3.2 Production Monitoring and Alerting (Analyzing); 3.3 Trace Analysis at Scale (Analyzing) |
| 4 Advanced Debugging and Incident Response (10%) | 4.1 Complex Failure Diagnosis (Analyzing); 4.2 Incident Response and Learning Loops (Evaluating) |
| 5 Evaluation Engineering and Quality Assurance (12%) | 5.1 Evaluation System Design (Evaluating and designing); 5.2 LLM-as-Judge Engineering (Analyzing); 5.3 Online Quality Measurement (Analyzing) |
| 6 Cost and Latency Optimization at Scale (8%) | 6.1 Cost Architecture at Scale (Evaluating); 6.2 Latency Engineering (Analyzing) |
| 7 Runtime Guardrails and Production Security (11%) | 7.1 Runtime Guardrail Systems (Evaluating); 7.2 Threat Defense and Adversarial Testing for Agentic Systems (Analyzing (and applying)); 7.3 Identity, Secrets, and Audit at Scale (Applying) |
| 8 Agent Fleet Operations for Software Delivery (10%) | 8.1 Parallel Agent Orchestration for Engineering Work (Evaluating (and diagnosing)); 8.2 Verification and AI Code Review Operations (Analyzing); 8.3 Unattended and Event-Driven Agent Operations (Applying); 8.4 Organization-Wide Coding Agent Configuration (Applying) |

## 3. Cross-domain principles

What the guide's skills and sample rationales treat as the better answer. Used to choose the correct answer and to design wrong ones. "Sample" means a sample question of [S01]; numbers are skills whose description supports the principle. Where the wording is our reading rather than the guide's own sentence, it says so.

| # | Principle | Basis |
|---|---|---|
| P1 | **Classify the failure before choosing the response.** Different stop conditions, failure origins or pipeline stages need different handling; one undifferentiated path is itself the root cause. | Sample 1; 2.1, 2.4 ("by stage"), 4.1 |
| P2 | **Fix the class that failed; do not scale the response.** More retries, wider backoff, a larger model or a permanent reroute amplifies cost or trades one failure for another when the mechanism is untouched. | Sample 1 (A, C, D), Sample 2 (B) |
| P3 | **Find the binding constraint first.** Capacity work on a limit that is not binding changes nothing (our reading of 2.2's "identifying whether rate limits, token throughput, or batch economics is the binding constraint"). | 2.2, 6.2 |
| P4 | **Do not let an unproven instrument decide.** A judge, gate or automated reviewer gets authority only after its agreement with human labels is measured and acceptable. | Sample 2; 5.2, 8.2 |
| P5 | **Enforce outside the model what must hold.** A prompt instruction is not an enforceable boundary; allowlists, approval gates, scoped access and hooks are. | Sample 3 (A, B); 7.1, 7.2, 7.3 |
| P6 | **Prevent, rather than detect, what cannot be undone.** Logging and after-the-fact review support investigation; they do not close a path to an irreversible effect. | Sample 3 (D); 7.1 |
| P7 | **Close the path that was demonstrated.** Prefer the control that removes one leg of the shown path (private data, untrusted input, external channel) over a general hardening step. | Sample 3; 7.2 |
| P8 | **Roll changes out progressively, with a way back.** Prompt, model, tool and schema changes are versioned, tested against breaking behavior changes, exposed in stages, and reversible. | 2.3, 4.2, 5.1 |
| P9 | **Keep failures visible.** Do not hide a degraded or partial result behind a success; the caller and the operator must be able to tell (our reading of the monitoring and degradation skills). | 2.1, 3.2, 4.1 |
| P10 | **Decide from production evidence.** The choice between patterns, tiers or strategies rests on measured cost, reliability and quality, not on preference. | 1.3, 3.3, 5.3, 6.1 |
| P11 | **Turn each incident into a lasting check.** Mitigate first, then convert the incident into regression evaluations, monitoring coverage and postmortem findings. | 4.2 |
| P12 | **Take the first step that makes the next decision trustworthy.** When an item asks what to do first, a later improvement that may help is not the answer if the evidence or the instrument is not yet reliable. | Sample 2 rationale |

## 4. Sample questions: angles

Our own words only; never copy the text. The angles to avoid are listed in `exam.md`, section 8.

| Sample | Skill | Pattern | What decides the answer |
|---|---|---|---|
| 1 | 2.1 | direct | Three stop conditions share one retry path; each needs its own handling |
| 2 | 5.2 | direct | The judge shows an order bias and weak agreement with people, and the question asks for the first step |
| 3 | 7.2 | symptom | The demonstrated path joins private data, untrusted text and an outside channel; a prompt rule is already in place and did not hold |

## 5. Sample style

- **Stem**: one paragraph of 78–82 words. It opens with the system and what it does, then the observed facts, then one short question. No code, no table, no bullet list.
- **Evidence**: described in prose ("Traces show …", "A red-team exercise shows …"). Few exact numbers; proportions are given in words.
- **What is not in the stem**: no industry detail that the answer does not need, no explanation of the mechanism being tested, no arithmetic. Degrees are given in words ("only slightly more than half", "far more often").
- **What the stem relies on**: the reader must already know what the terms mean (rate limit, length stop, declined request, order bias).
- **Question**: carries the criterion in operational words: which change best improves reliability, which action to take first, which control most directly closes the path.
- **Options**: four, 18–27 words each, one sentence, "action + aim or reason" (so that / since / because). All four carry a reason with similar weight.
- **Wrong options**: plausible operational moves. They amplify the problem, act on another component, may help later but not first, trade one failure for another, or detect instead of prevent.
- **Rationale**: names why each wrong option fails, usually "does not address the cause that the evidence shows".

## 6. Changes from the previous guide

None. Version 1.0 is the first published version. [S01]
