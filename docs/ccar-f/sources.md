# CCAR-F 公式資料の台帳

CCAR-F の自作の問題で根拠にする公式資料の一覧です（`AGENTS.md` の「3-1」）。
まとめ資料（`notes/`）と出題計画（`plan/`）では、資料をここの番号（`S10` など）で指します。

- 取得：`./dev py tools/fetch_sources.py --exam ccar-f`。この表の資料を `.cache/ccar-f/sources/<番号>.<拡張子>` に保存し、取得日時・URL・ハッシュを `.cache/ccar-f/sources/manifest.json` に記録します（git の管理対象外）。
  公式ドキュメントは Markdown 版を、試験ガイドは PDF とそのテキストを、記事は HTML から取り出した本文を保存します。
  取得すると、資料を種類ごとに読みやすい形にした `.cache/ccar-f/sources/chunks/` と、その索引 `.cache/ccar-f/sources/index/` も作ります。**資料は `chunks/` のファイルを索引から選んで読みます**（元のファイルは読みません。「読み方の例外」）。
- 資料を足すときは、この表に行を足してから取得し直します。番号は一度決めたら変えません（まとめ資料から参照するため）。
- 正解の根拠は**試験ガイド（S01）が最優先**です。現行のドキュメントとの違いは `notes/` の「Guide vs current docs」に記録します。

## 資料

| 番号 | 資料 | URL | 種類 | 主な TS |
|---|---|---|---|---|
| S01 | Claude Certified Architect – Foundations Exam Guide v1.1 | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf | 試験ガイド | すべて |
| S10 | Claude Code: Manage Claude's memory | https://code.claude.com/docs/en/memory.md | Claude Code | 3.1, 3.2, 3.3, 3.5, 3.6, 4.1, 5.4 |
| S11 | Claude Code: Skills | https://code.claude.com/docs/en/skills.md | Claude Code | 3.1, 3.2, 3.3, 3.4, 4.5 |
| S12 | Claude Code: Commands | https://code.claude.com/docs/en/commands.md | Claude Code | 3.1, 3.2, 3.4, 3.5, 3.6, 4.1, 4.5, 4.6, 5.1, 5.4 |
| S13 | Claude Code: Subagents | https://code.claude.com/docs/en/sub-agents.md | Claude Code | 1.3, 2.3, 2.5, 3.1, 3.2, 3.3, 3.4, 4.6, 5.3, 5.4 |
| S14 | Claude Code: Common workflows | https://code.claude.com/docs/en/common-workflows.md | Claude Code | 1.7, 3.4, 3.5, 3.6, 4.5, 5.4 |
| S15 | Claude Code: Best practices | https://code.claude.com/docs/en/best-practices.md | Claude Code | 1.6, 2.5, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 4.1, 4.6, 5.1, 5.4 |
| S16 | Claude Code: CLI reference | https://code.claude.com/docs/en/cli-reference.md | Claude Code | 1.7, 2.5, 3.1, 3.2, 3.4, 3.5, 3.6, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 5.4 |
| S17 | Claude Code: Run Claude Code programmatically (headless) | https://code.claude.com/docs/en/headless.md | Claude Code | 3.1, 3.2, 3.5, 3.6, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6 |
| S18 | Claude Code: GitHub Actions | https://code.claude.com/docs/en/github-actions.md | Claude Code | 3.2, 3.6, 4.6 |
| S19 | Claude Code: MCP | https://code.claude.com/docs/en/mcp.md | Claude Code | 2.4, 3.2 |
| S20 | Claude Code: Hooks reference | https://code.claude.com/docs/en/hooks.md | Claude Code | 1.5, 3.3, 3.4, 3.5 |
| S21 | Claude Code: Tools reference | https://code.claude.com/docs/en/tools-reference.md | Claude Code | 1.3, 2.3, 2.4, 2.5, 3.2, 3.3, 3.4, 3.5, 5.2 |
| S22 | Claude Code: Permission modes | https://code.claude.com/docs/en/permission-modes.md | Claude Code | 3.4, 3.5, 3.6, 5.4 |
| S23 | Claude Code: Sessions | https://code.claude.com/docs/en/sessions.md | Claude Code | 1.7, 3.6 |
| S24 | Claude Code: Context window | https://code.claude.com/docs/en/context-window.md | Claude Code | 3.1, 3.2, 3.3, 3.4, 5.1, 5.4 |
| S25 | Claude Code: Large codebases | https://code.claude.com/docs/en/large-codebases.md | Claude Code | 2.5, 3.1, 3.2, 3.3, 3.4, 5.4 |
| S30 | Agent SDK: Overview | https://code.claude.com/docs/en/agent-sdk/overview.md | Agent SDK | 1.1, 1.2 |
| S31 | Agent SDK: How the agent loop works | https://code.claude.com/docs/en/agent-sdk/agent-loop.md | Agent SDK | 1.1, 2.5, 3.4, 5.1, 5.2, 5.3, 5.4 |
| S32 | Agent SDK: Subagents in the SDK | https://code.claude.com/docs/en/agent-sdk/subagents.md | Agent SDK | 1.2, 1.3, 2.3, 2.5, 5.1, 5.3, 5.4, 5.6 |
| S33 | Agent SDK: Work with sessions | https://code.claude.com/docs/en/agent-sdk/sessions.md | Agent SDK | 1.3, 1.7, 3.5, 5.1, 5.2, 5.4 |
| S34 | Agent SDK: Hooks | https://code.claude.com/docs/en/agent-sdk/hooks.md | Agent SDK | 1.4, 1.5, 2.2, 5.1, 5.2, 5.3 |
| S35 | Agent SDK: Permissions | https://code.claude.com/docs/en/agent-sdk/permissions.md | Agent SDK | 1.3, 1.4, 2.3, 2.5, 3.4, 3.5, 5.2 |
| S36 | Agent SDK: Custom tools | https://code.claude.com/docs/en/agent-sdk/custom-tools.md | Agent SDK | 2.1, 2.2, 2.3, 2.4, 2.5, 5.2, 5.3 |
| S37 | Agent SDK: MCP | https://code.claude.com/docs/en/agent-sdk/mcp.md | Agent SDK | 2.4 |
| S38 | Agent SDK: Claude Code features in the SDK | https://code.claude.com/docs/en/agent-sdk/claude-code-features.md | Agent SDK | 2.4, 3.1, 3.2, 3.3 |
| S39 | Agent SDK: Structured outputs | https://code.claude.com/docs/en/agent-sdk/structured-outputs.md | Agent SDK | 3.6, 4.2, 4.3, 4.4 |
| S40 | Agent SDK: Python reference | https://code.claude.com/docs/en/agent-sdk/python.md | Agent SDK | 1.3, 1.5, 1.7, 2.1, 2.2, 2.3, 2.4, 2.5, 3.4, 3.5, 4.4, 4.5, 5.1, 5.2, 5.3, 5.4, 5.6 |
| S50 | Claude API: Tool use overview | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview.md | Claude API | 2.1, 2.3, 4.3, 4.4 |
| S51 | Claude API: Define tools | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md | Claude API | 2.1, 2.3, 4.2, 4.3, 4.4, 5.5 |
| S52 | Claude API: Handle tool calls | https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls.md | Claude API | 1.1, 2.2, 4.4, 5.3, 5.6 |
| S53 | Claude API: How tool use works | https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works.md | Claude API | 1.1, 4.2, 4.3, 4.4, 4.5 |
| S54 | Claude API: Parallel tool use | https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use.md | Claude API | 1.3, 2.3, 4.3 |
| S55 | Claude API: Strict tool use | https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use.md | Claude API | 4.2, 4.3, 4.4 |
| S56 | Claude API: Manage tool context | https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context.md | Claude API | 5.1 |
| S57 | Claude API: Structured outputs | https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md | Claude API | 4.2, 4.3, 4.4, 5.5, 5.6 |
| S58 | Claude API: Handling stop reasons | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md | Claude API | 1.1 |
| S59 | Claude API: Batch processing | https://platform.claude.com/docs/en/build-with-claude/batch-processing.md | Claude API | 4.5 |
| S60 | Claude API: Prompt engineering overview | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview.md | Claude API | 4.1, 4.2, 4.5 |
| S61 | Claude API: Prompting best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md | Claude API | 2.1, 3.5, 4.1, 4.2, 4.3, 4.4, 4.6, 5.1, 5.2, 5.5, 5.6 |
| S62 | Claude API: Reduce hallucinations | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations.md | Claude API | 4.1, 4.2, 4.3, 4.4, 5.2, 5.3, 5.5, 5.6 |
| S63 | Claude API: Increase output consistency | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency.md | Claude API | 3.5, 4.2, 4.3, 5.2 |
| S64 | Claude API: Define success criteria and build evaluations | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md | Claude API | 4.1, 4.4, 4.5, 4.6, 5.2, 5.5 |
| S65 | Claude API: Context windows | https://platform.claude.com/docs/en/build-with-claude/context-windows.md | Claude API | 4.5, 4.6, 5.1 |
| S66 | Claude API: Working with messages | https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md | Claude API | 1.1, 4.1, 4.2, 4.3, 5.1 |
| S67 | Claude API: Citations | https://platform.claude.com/docs/en/build-with-claude/citations.md | Claude API | 5.6 |
| S68 | Claude API: Prompting Claude Opus 5.5 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md | Claude API | 4.1, 4.2, 4.6, 5.2, 5.6 |
| S69 | Claude API: Prompting Claude Sonnet 5.5 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md | Claude API | 4.1, 4.2, 4.4, 4.6, 5.2 |
| S72 | Claude API: Prompting Claude Opus 4.8 | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8.md | Claude API | 4.1, 4.2, 4.4, 4.5, 4.6, 5.2, 5.5 |
| S70 | MCP specification 2026-07-28: Tools | https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md | MCP | 2.1, 2.2, 2.4, 5.3 |
| S71 | MCP specification 2026-07-28: Resources | https://modelcontextprotocol.io/specification/2026-07-28/server/resources.md | MCP | 2.4 |
| S80 | Anthropic: Building effective agents | https://www.anthropic.com/research/building-effective-agents | 記事 | 1.1, 1.2, 1.6, 4.2, 4.4, 4.6, 5.2, 5.3, 5.5 |
| S81 | Anthropic: How we built our multi-agent research system | https://www.anthropic.com/research/multi-agent-research-system | 記事 | 1.2, 1.3, 2.2, 2.3, 5.1, 5.3, 5.4, 5.5, 5.6 |
| S82 | Anthropic: Writing effective tools for agents | https://www.anthropic.com/research/writing-tools-for-agents | 記事 | 2.1, 2.2, 2.3, 2.4, 5.1, 5.3 |
| S83 | Anthropic: Effective context engineering for AI agents | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 記事 | 2.5, 4.1, 4.2, 4.6, 5.1, 5.2, 5.4, 5.6 |
| S84 | Anthropic: Building agents with the Claude Agent SDK | https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk | 記事 | 1.1, 3.5, 4.4, 4.6, 5.2, 5.5 |

## TS ごとの資料

試験ガイド（S01）は、すべての TS の根拠です（下の表では省略）。
「ガイドのみ」は、公式ドキュメントに直接の記述が見つかっていない TS です。まとめ資料を書くときに探し直し、それでもなければガイドだけを根拠にします。

| TS | 資料 |
|---|---|
| 1.1 Agentic loops | S30, S31, S52, S53, S58, S66, S80, S84 |
| 1.2 Coordinator-subagent patterns | S30, S32, S80, S81 |
| 1.3 Subagent invocation, context passing, spawning | S13, S21, S32, S33, S35, S40, S54, S81 |
| 1.4 Enforcement and handoff patterns | S15, S34, S35, S54 |
| 1.5 Agent SDK hooks | S15, S20, S34, S35, S40 |
| 1.6 Task decomposition | S15, S80 |
| 1.7 Session state, resumption, forking | S14, S16, S23, S33, S40 |
| 2.1 Tool interfaces and descriptions | S36, S40, S50, S51, S61, S70, S82 |
| 2.2 Structured error responses | S34, S36, S40, S52, S70, S81, S82 |
| 2.3 Tool distribution and tool choice | S13, S21, S32, S35, S36, S40, S50, S51, S54, S81, S82 |
| 2.4 MCP servers in Claude Code and agents | S19, S21, S36, S37, S38, S40, S70, S71, S82 |
| 2.5 Built-in tools | S13, S15, S16, S21, S25, S31, S32, S35, S36, S40, S83 |
| 3.1 CLAUDE.md hierarchy | S10, S11, S12, S13, S15, S16, S17, S24, S25, S38 |
| 3.2 Slash commands and skills | S10, S11, S12, S13, S15, S16, S17, S18, S19, S21, S24, S25, S38 |
| 3.3 Path-specific rules | S10, S11, S13, S15, S20, S21, S24, S25, S38 |
| 3.4 Plan mode vs direct execution | S11, S12, S13, S14, S15, S16, S20, S21, S22, S24, S25, S31, S35, S40 |
| 3.5 Iterative refinement | S10, S12, S14, S15, S16, S17, S20, S21, S22, S33, S35, S40, S61, S63, S84 |
| 3.6 CI/CD | S10, S12, S14, S15, S16, S17, S18, S22, S23, S39 |
| 4.1 Explicit criteria | S10, S12, S15, S16, S17, S60, S61, S62, S64, S66, S68, S69, S72, S83 |
| 4.2 Few-shot prompting | S16, S17, S39, S51, S53, S55, S57, S60, S61, S62, S63, S66, S68, S69, S72, S80, S83 |
| 4.3 Structured output with tool use and JSON schemas | S16, S17, S39, S50, S51, S53, S54, S55, S57, S61, S62, S63, S66 |
| 4.4 Validation, retry, feedback loops | S16, S17, S39, S40, S50, S51, S52, S53, S55, S57, S61, S62, S64, S69, S72, S80, S84 |
| 4.5 Batch processing | S11, S12, S14, S16, S17, S40, S53, S59, S60, S64, S65, S72 |
| 4.6 Multi-instance and multi-pass review | S12, S13, S15, S16, S17, S18, S61, S64, S65, S68, S69, S72, S80, S83, S84 |
| 5.1 Conversation context | S12, S15, S24, S31, S32, S33, S34, S40, S56, S61, S65, S66, S81, S82, S83 |
| 5.2 Escalation and ambiguity | S21, S31, S33, S34, S35, S36, S40, S61, S62, S63, S64, S68, S69, S72, S80, S83, S84 |
| 5.3 Error propagation | S13, S31, S32, S34, S36, S40, S52, S62, S70, S80, S81, S82 |
| 5.4 Large codebase exploration | S10, S12, S13, S14, S15, S16, S22, S24, S25, S31, S32, S33, S40, S81, S83 |
| 5.5 Human review and confidence calibration | S51, S57, S61, S62, S64, S72, S80, S81, S84 |
| 5.6 Provenance and uncertainty | S32, S40, S52, S57, S61, S62, S67, S68, S81, S83 |

## 読み方の例外

取得した資料は、`fetch_sources.py` が種類ごとに読みやすい形にします（`docs/ccar-f/batches.md` の「7」）。記事と試験ガイドは通して読み、リファレンス（Markdown のドキュメント・仕様）は大きければ章ごとのファイルに分けます。
リファレンスの読み方を変えたいときだけ、この表に書きます（読み方は `通読` か `分割`）。書いたら `./dev py tools/fetch_sources.py --exam ccar-f --index` で作り直します。

| 番号 | 読み方 | 理由 |
|---|---|---|
