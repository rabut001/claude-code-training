# Claude Certified Architect – Foundations（`ccar-f-2612`）：試験全体のまとめ

- スキルごとの内容は `ts/<スキル>.md`。書き方は `docs/authoring/notes.md`。約15KBまで
- 確かめた日：2026-12-26（旧版の `docs/ccar-f/notes/00-exam.md` の「1」〜「4」を、v1.2 と照らして移した）
- 下は英語で書く。差の一覧と、スキルごとの方針は置かない

## 1. Exam format

From the exam guide v1.2 [S01]:

- 60 items, "Scenario-based multiple-choice items". All 12 samples have four options and one correct answer.
- 4 scenarios are drawn at random from a bank of 6; each scenario frames a set of questions.
- 120 minutes. Scaled score 100–1,000; passing score 720. The score report also gives percent correct by domain.
- Intended candidate: a solution architect with 6+ months of practical experience building with the Claude APIs, the Agent SDK, Claude Code, and MCP.
- Items are written against the task statements in section 6 of the guide, and are grounded in realistic scenarios.

## 2. Domains and skills

| Domain (weight) | Skills |
|---|---|
| D1 Agentic Architecture & Orchestration (27%) | 1.1–1.7 |
| D2 Tool Design & MCP Integration (18%) | 2.1–2.5 |
| D3 Claude Code Configuration & Workflows (20%) | 3.1–3.6 |
| D4 Prompt Engineering & Structured Output (20%) | 4.1–4.6 |
| D5 Context Management & Reliability (15%) | 5.1–5.6 |

Each item belongs to one scenario, and its domain must be one of that scenario's primary domains [S01]. The descriptions in `data/exams/ccar-f-2612.json` are in our own words.

| Scenario | Primary domains | Skills that can be placed here |
|---|---|---|
| S1 Customer Support Resolution Agent | D1, D2, D5 | 1.1, 1.4, 1.5, 2.1, 2.2, 2.3, 5.1, 5.2 |
| S2 Code Generation with Claude Code | D3, D5 | 3.1, 3.2, 3.3, 3.4, 3.5, 5.4 |
| S3 Multi-Agent Research System | D1, D2, D5 | 1.1, 1.2, 1.3, 1.6, 2.1, 2.2, 2.3, 5.1, 5.3, 5.4, 5.6 |
| S4 Developer Productivity with Claude | D1, D2, D3 | 1.1, 1.3, 1.5, 1.6, 1.7, 2.1, 2.3, 2.4, 2.5, 3.1, 3.2, 3.4, 3.5 |
| S5 Claude Code for Continuous Integration | D3, D4 | 3.1, 3.6, 4.1, 4.2, 4.4, 4.5, 4.6 |
| S6 Structured Data Extraction | D4, D5 | 4.2, 4.3, 4.4, 4.5, 5.5 |

The fixed setting of each scenario, and the table that maps symptoms to skills, are in `scenarios/s1.md` to `scenarios/s6.md`.

## 3. Cross-domain principles

These run through the guide's objectives and the explanations of its sample questions. Use them to decide which answer is best, and to design wrong options that a competent engineer could plausibly choose.

| # | Principle | Basis |
|---|---|---|
| P1 | **Guarantees belong in code; judgment belongs in prompts.** When a rule must always hold (identity checks before refunds, spending limits), use programmatic enforcement such as hooks, permission rules, or prerequisite gates. Prompt instructions have a non-zero failure rate. When the problem is judgment (when to escalate, output format), improve the prompt. | [S01] 1.4, 1.5, 3.1, samples 1, 3 |
| P2 | **Fix the root cause, at the right size.** Prefer the change that addresses the stated cause with the least added machinery, especially when the question asks for the "first step". Classifiers, routing layers, and new infrastructure are wrong when a description, prompt, or configuration fix addresses the cause. | [S01] samples 2, 3, 11 |
| P3 | **When every component succeeds but the whole fails, look upstream.** A component that did what it was told is not the root cause. | [S01] 1.2, sample 7 |
| P4 | **Give each agent only what its role needs.** Scope tools per agent; add a narrow cross-role tool for a frequent need rather than full access. | [S01] 2.3, sample 9 |
| P5 | **Make information explicit and structured.** Subagents do not inherit context; errors should carry their type and what was attempted; findings should keep their sources. Generic or implicit information leads to wrong recovery decisions and lost attribution. | [S01] 1.3, 2.2, 5.3, 5.6, sample 8 |
| P6 | **Do not hide failures, and do not overreact to them.** Returning empty results as success and stopping the whole workflow on one failure are both wrong. | [S01] 5.3, sample 8 |
| P7 | **Capacity does not fix structure.** A bigger model, a larger context window, or more retries does not fix attention dilution, missing information, or a bad decomposition. | [S01] 4.4, 4.6, sample 12 |

## 4. Sample questions: angles

Our own words only; never copy the text. The angles to avoid are listed in `exam.md`, section 8. The 12 samples are the same in v1.1 and v1.2.

| Sample | Skill (scenario) | Pattern | What decides the answer |
|---|---|---|---|
| 1 | 1.4 (S1) | symptom | A required tool order needs enforcement in code; prompts only make it likely |
| 2 | 2.1 (S1) | direct | Tool descriptions drive selection, and improving them is the smallest effective first step |
| 3 | 5.2 (S1) | symptom | The decision boundary is unclear, so explicit criteria come before new machinery |
| 4 | 3.2 (S2) | knowledge | Project-level commands live in the repository |
| 5 | 3.4 (S2) | direct | The complexity is already stated, so plan before changing |
| 6 | 3.3 (S2) | tradeoff | Path patterns apply wherever the files are; directory files and inference do not |
| 7 | 1.2 (S3) | direct | The coordinator's own subtasks were too narrow |
| 8 | 5.3 (S3) | direct | Recovery decisions need structured error context |
| 9 | 2.3 (S3) | tradeoff | A narrow tool for the common case keeps least privilege and removes most round trips |
| 10 | 3.6 (S5) | knowledge | The documented flag for non-interactive runs |
| 11 | 4.5 (S5) | tradeoff | Batches have no latency guarantee, so only the job nobody waits for moves |
| 12 | 4.6 (S5) | symptom | Attention is diluted across many files, so split the review into focused passes |

No sample uses S4 or S6; their style is inferred from the skill descriptions.

## 5. Sample style

- Stems run 33–91 words, median about 50. They open with the system or what was observed, addressed to "you" or "your team", and end with one question.
- The tested mechanism is never explained in the stem.
- Numbers appear as evidence of scale. Only sample 9 turns on a proportion, and none needs arithmetic.
- Four options of 8–35 words, each an action or, for a root-cause question, a claim about one component. The correct option is the longest in 4 of 12.
- Wrong options are recognizable approaches: a weaker guarantee, blaming a component that works, machinery that is too large, a different problem, the wrong scope, a feature that does not exist, or hiding or overreacting to a failure.

## 6. Changes from the previous guide

From v1.1 to v1.2 (whole text compared word by word, 2026-12-26). Nothing was removed; domains, weights, the 30 task statement titles, scenarios, samples, item count, time, and passing score are the same.

| Where | Change |
|---|---|
| Item format | "Multiple-choice and multiple-response items; each item states how many responses to select" became "Scenario-based multiple-choice items" |
| 3.1 Knowledge | Permission rules in settings files and hooks, as enforced configuration |
| 3.1 Skills | Choosing among CLAUDE.md instructions, permission rules, and hooks: a preference, a prohibition, or an action that must run every time |
| 3.6 Knowledge | `--max-turns` and `--max-budget-usd`; `--system-prompt` and `--append-system-prompt` (replace or extend); `REVIEW.md` as instructions for code review only |
| 3.6 Skills | Turn and budget limits so that a pipeline run stops by itself; repository review instructions that tune what automated review flags and skips |
| 5.1 Knowledge | Sliding windows over conversation history and retrieved results; the context that tool definitions consume |
| In-scope topics | One new line (enforcement and CI/CD controls); "sliding windows, tool definition size" added to context window optimization |
