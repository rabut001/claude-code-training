# CCDV-F（2026/12/07 以降）公式資料の台帳

CCDV-F（試験ID `ccdv-f-2612`）の自作の問題で根拠にする公式資料の一覧です（`AGENTS.md` の「3-1」）。
まとめ資料（`notes/`）と出題計画（`plan/`）では、資料をここの番号（`S10` など）で指します。番号は CCAR-F の台帳（`docs/ccar-f/sources.md`）とは別です。

- 取得：`./dev py tools/fetch_sources.py --exam ccdv-f-2612`。この表の資料を `.cache/ccdv-f-2612/sources/<番号>.<拡張子>` に保存し、取得日時・URL・ハッシュを `.cache/ccdv-f-2612/sources/manifest.json` に記録します（git の管理対象外）。
  公式ドキュメントは Markdown 版を、試験ガイドは PDF とそのテキストを、記事は HTML から取り出した本文を保存します。
  取得すると、資料を種類ごとに読みやすい形にした `.cache/ccdv-f-2612/sources/chunks/` と、その索引 `.cache/ccdv-f-2612/sources/index/` も作ります。**資料は `chunks/` のファイルを索引から選んで読みます**（元のファイルは読みません。「読み方の例外」）。
- 資料を足すときは、この表に行を足してから取得し直します。番号は一度決めたら変えません（まとめ資料から参照するため）。空いている番号（S04〜S09、S34）から使います。
- 正解の根拠は**試験ガイド（S01）が最優先**です。現行のドキュメントとの違いは `notes/` の「Guide vs current docs」に記録します。
- 古い版の試験ガイド（v1.0）と、古い版の問題集（Breeganzo）は根拠にしません。v1.0 は、範囲の違いを調べるときに見るだけです（`docs/tasks/claude-003-ccdv-f-2612-roadmap.md` の「2-2」）。
- スキルの番号は `docs/tasks/claude-003-ccdv-f-2612-roadmap.md` の「2-1」です。

## 資料

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S01 | Claude Certified Developer – Foundations Exam Guide v1.1（2026/12/07 から有効） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf | 試験ガイド | すべて |
| S02 | Claude API: Handle errors | https://platform.claude.com/docs/en/api/handle-errors.md | Claude API | 2.4 |
| S03 | Claude API: Refusals and fallback | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback.md | Claude API | 2.4 |
| S10 | Claude Code: Manage Claude's memory | https://code.claude.com/docs/en/memory.md | Claude Code | 2.2, 2.3, 3.1, 3.2 |
| S11 | Claude Code: Skills | https://code.claude.com/docs/en/skills.md | Claude Code | 3.2, 8.3 |
| S12 | Claude Code: Commands | https://code.claude.com/docs/en/commands.md | Claude Code | 3.1, 3.2 |
| S13 | Claude Code: Subagents | https://code.claude.com/docs/en/sub-agents.md | Claude Code | 3.2 |
| S14 | Claude Code: Hooks reference | https://code.claude.com/docs/en/hooks.md | Claude Code | 1.2, 3.2, 7.2 |
| S15 | Claude Code: Hooks guide | https://code.claude.com/docs/en/hooks-guide.md | Claude Code | 1.2, 3.2, 7.2 |
| S16 | Claude Code: Settings | https://code.claude.com/docs/en/settings.md | Claude Code | 2.3, 3.1 |
| S17 | Claude Code: Permission modes | https://code.claude.com/docs/en/permission-modes.md | Claude Code | 3.1, 7.2 |
| S18 | Claude Code: Permissions | https://code.claude.com/docs/en/permissions.md | Claude Code | 7.2 |
| S19 | Claude Code: CLI reference | https://code.claude.com/docs/en/cli-reference.md | Claude Code | 3.1 |
| S20 | Claude Code: Run Claude Code programmatically (headless) | https://code.claude.com/docs/en/headless.md | Claude Code | 2.3, 3.1 |
| S21 | Claude Code: Sessions | https://code.claude.com/docs/en/sessions.md | Claude Code | 3.1 |
| S22 | Claude Code: Platforms | https://code.claude.com/docs/en/platforms.md | Claude Code | 2.2, 3.1 |
| S23 | Claude Code: Features overview | https://code.claude.com/docs/en/features-overview.md | Claude Code | 3.2, 8.3 |
| S24 | Claude Code: Plugins overview | https://code.claude.com/docs/en/plugins/overview.md | Claude Code | 3.2 |
| S25 | Claude Code: Create a plugin marketplace | https://code.claude.com/docs/en/plugins/create-marketplace.md | Claude Code | 3.2 |
| S26 | Claude Code: Plugin dependencies | https://code.claude.com/docs/en/plugins/dependencies.md | Claude Code | 2.3, 3.2 |
| S27 | Claude Code: GitHub Actions | https://code.claude.com/docs/en/github-actions.md | Claude Code | 2.3 |
| S28 | Claude Code: MCP | https://code.claude.com/docs/en/mcp.md | Claude Code | 8.2, 8.3 |
| S29 | Claude Code: Security | https://code.claude.com/docs/en/security.md | Claude Code | 7.1 |
| S30 | Claude Code: Best practices | https://code.claude.com/docs/en/best-practices.md | Claude Code | 3.1, 3.2 |
| S31 | Claude Code: Context window | https://code.claude.com/docs/en/context-window.md | Claude Code | 3.1, 6.1 |
| S32 | Claude Code: Tools reference | https://code.claude.com/docs/en/tools-reference.md | Claude Code | 8.3 |
| S33 | Claude Code: Model configuration | https://code.claude.com/docs/en/model-config.md | Claude Code | 1.3, 3.1, 6.1 |
| S35 | Agent SDK: Overview | https://code.claude.com/docs/en/agent-sdk/overview.md | Agent SDK | 1.1, 1.2 |
| S36 | Agent SDK: How the agent loop works | https://code.claude.com/docs/en/agent-sdk/agent-loop.md | Agent SDK | 1.1, 1.2, 1.3, 6.1 |
| S37 | Agent SDK: Hooks | https://code.claude.com/docs/en/agent-sdk/hooks.md | Agent SDK | 1.2, 7.2 |
| S38 | Agent SDK: Permissions | https://code.claude.com/docs/en/agent-sdk/permissions.md | Agent SDK | 1.2, 7.1, 7.2 |
| S39 | Agent SDK: Custom tools | https://code.claude.com/docs/en/agent-sdk/custom-tools.md | Agent SDK | 1.2, 8.1, 8.3 |
| S40 | Agent SDK: Subagents in the SDK | https://code.claude.com/docs/en/agent-sdk/subagents.md | Agent SDK | 1.1, 1.2, 1.3, 6.1 |
| S41 | Agent SDK: Work with sessions | https://code.claude.com/docs/en/agent-sdk/sessions.md | Agent SDK | 1.3, 2.2, 6.1 |
| S42 | Agent SDK: Hosting | https://code.claude.com/docs/en/agent-sdk/hosting.md | Agent SDK | 1.1 |
| S43 | Agent SDK: Secure deployment | https://code.claude.com/docs/en/agent-sdk/secure-deployment.md | Agent SDK | 7.1, 7.2, 7.3 |
| S44 | Agent SDK: MCP | https://code.claude.com/docs/en/agent-sdk/mcp.md | Agent SDK | 8.2 |
| S45 | Managed Agents: Overview | https://platform.claude.com/docs/en/managed-agents/overview.md | Managed Agents | 1.1 |
| S46 | Managed Agents: Choosing an environment | https://platform.claude.com/docs/en/managed-agents/choosing-an-environment.md | Managed Agents | 1.1 |
| S47 | Managed Agents: Sessions | https://platform.claude.com/docs/en/managed-agents/sessions.md | Managed Agents | 1.1, 2.2 |
| S48 | Managed Agents: Tools | https://platform.claude.com/docs/en/managed-agents/tools.md | Managed Agents | 2.2 |
| S49 | Claude API: Claude in Amazon Bedrock | https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock.md | Claude API | 2.2 |
| S50 | Claude API: Working with messages | https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md | Claude API | 2.1, 2.2, 5.1 |
| S51 | Claude API: Streaming messages | https://platform.claude.com/docs/en/build-with-claude/streaming.md | Claude API | 2.1, 2.4 |
| S52 | Claude API: Handling stop reasons | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md | Claude API | 2.1, 2.4, 4.2, 6.3 |
| S53 | Claude API: Vision | https://platform.claude.com/docs/en/build-with-claude/vision.md | Claude API | 2.1 |
| S54 | Claude API: Files API | https://platform.claude.com/docs/en/build-with-claude/files.md | Claude API | 2.4, 6.4 |
| S55 | Claude API: Reduce hallucinations | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations.md | Claude API | 4.2, 6.4 |
| S56 | Claude API: Errors | https://platform.claude.com/docs/en/api/errors.md | Claude API | 2.4, 4.2 |
| S57 | Claude API: Rate limits | https://platform.claude.com/docs/en/api/rate-limits.md | Claude API | 2.4 |
| S58 | Claude API: Thinking | https://platform.claude.com/docs/en/build-with-claude/thinking.md | Claude API | 2.1, 5.1 |
| S59 | Claude API: Effort | https://platform.claude.com/docs/en/build-with-claude/effort.md | Claude API | 5.1 |
| S60 | Claude API: Prompt caching | https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md | Claude API | 2.1, 5.3 |
| S61 | Claude API: Batch processing | https://platform.claude.com/docs/en/build-with-claude/batch-processing.md | Claude API | 2.1, 4.1, 5.3 |
| S62 | Claude API: Token counting | https://platform.claude.com/docs/en/build-with-claude/token-counting.md | Claude API | 5.1, 5.3 |
| S63 | Claude API: Context windows | https://platform.claude.com/docs/en/build-with-claude/context-windows.md | Claude API | 1.3, 5.1, 6.1 |
| S64 | Claude API: Compaction | https://platform.claude.com/docs/en/build-with-claude/compaction.md | Claude API | 1.3, 6.1 |
| S65 | Claude API: Context editing | https://platform.claude.com/docs/en/build-with-claude/context-editing.md | Claude API | 1.3, 6.1 |
| S66 | Claude API: Choosing a model | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model.md | Claude API | 5.1, 5.2 |
| S67 | Claude API: Model IDs and versions | https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions.md | Claude API | 2.3, 5.2 |
| S68 | Claude API: Model deprecations | https://platform.claude.com/docs/en/about-claude/model-deprecations.md | Claude API | 2.3, 5.2 |
| S69 | Claude API: Pricing | https://platform.claude.com/docs/en/about-claude/pricing.md | Claude API | 5.2, 5.3 |
| S70 | Claude API: Structured outputs | https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md | Claude API | 2.1, 2.2, 6.3 |
| S71 | Claude API: Tool use overview | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview.md | Claude API | 2.1, 8.1 |
| S72 | Claude API: Define tools | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md | Claude API | 6.3, 8.1 |
| S73 | Claude API: Handle tool calls | https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls.md | Claude API | 1.2, 2.1, 8.1 |
| S74 | Claude API: Prompting best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md | Claude API | 2.2, 4.1, 4.2, 5.1, 6.2, 6.4 |
| S75 | Claude API: Define success criteria and build evaluations | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md | Claude API | 4.1, 4.2, 5.2, 6.2 |
| S76 | Claude API: Citations | https://platform.claude.com/docs/en/build-with-claude/citations.md | Claude API | 6.4 |
| S77 | Claude API: Mitigate jailbreaks and prompt injections | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md | Claude API | 6.2, 7.1 |
| S78 | Claude API: API keys | https://platform.claude.com/docs/en/manage-claude/api-keys.md | Claude API | 7.3 |
| S79 | Claude API: Workspaces | https://platform.claude.com/docs/en/manage-claude/workspaces.md | Claude API | 7.3 |
| S80 | MCP: Understanding MCP servers | https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts.md | MCP | 8.2 |
| S81 | MCP: Build an MCP server | https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server.md | MCP | 8.2 |
| S82 | MCP specification 2026-07-28: Transports | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md | MCP | 8.2 |
| S83 | MCP specification 2026-07-28: Authorization | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/index.md | MCP | 8.2 |
| S84 | MCP specification 2026-07-28: Tools | https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md | MCP | 8.2 |
| S85 | MCP specification 2026-07-28: Resources | https://modelcontextprotocol.io/specification/2026-07-28/server/resources.md | MCP | 8.2 |
| S86 | MCP specification 2026-07-28: Prompts | https://modelcontextprotocol.io/specification/2026-07-28/server/prompts.md | MCP | 8.2 |
| S87 | Anthropic: Building effective agents | https://www.anthropic.com/research/building-effective-agents | 記事 | 1.1, 1.3 |
| S88 | Anthropic: Writing effective tools for agents | https://www.anthropic.com/research/writing-tools-for-agents | 記事 | 4.1, 8.1, 8.3 |
| S89 | Anthropic: Effective context engineering for AI agents | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 記事 | 1.3, 4.2, 6.1, 6.4 |
| S90 | Anthropic: How we built our multi-agent research system | https://www.anthropic.com/research/multi-agent-research-system | 記事 | 1.1, 1.3, 4.1 |
| S91 | Anthropic: Building agents with the Claude Agent SDK | https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk | 記事 | 1.1 |
| S92 | Anthropic: Demystifying evals for AI agents | https://www.anthropic.com/research/demystifying-evals-for-ai-agents | 記事 | 4.1, 4.2, 5.2 |
| S93 | Anthropic: Equipping agents with Agent Skills | https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills | 記事 | 8.3 |
| S94 | Anthropic: Code execution with MCP for efficient agents | https://www.anthropic.com/research/code-execution-with-mcp | 記事 | 8.3 |
| S95 | Anthropic: Effective harnesses for long-running agents | https://www.anthropic.com/research/effective-harnesses-for-long-running-agents | 記事 | 1.3, 6.1 |
| S96 | Anthropic: Contextual retrieval in AI systems | https://www.anthropic.com/research/contextual-retrieval | 記事 | 6.4 |
| S97 | Anthropic: Making Claude Code safer with sandboxing | https://www.anthropic.com/research/claude-code-sandboxing | 記事 | 7.1, 7.2 |
| S98 | Anthropic: Introducing advanced tool use for Claude | https://www.anthropic.com/research/advanced-tool-use | 記事 | 8.1 |
| S99 | Anthropic: Scaling Managed Agents with stable interfaces | https://www.anthropic.com/research/managed-agents | 記事 | 1.1 |

## スキルごとの資料

試験ガイド（S01）は、すべてのスキルの根拠です（下の表では省略）。
まとめ資料を書くときに資料が足りなければ、公式資料から探して台帳に足します。公式ドキュメントに直接の記述がない点は、ガイドだけを根拠にし、まとめ資料にそう書きます。

| スキル | 資料 |
|---|---|
| 1.1 Architecture and Runtime Selection | S35, S36, S40, S42, S45, S46, S47, S87, S90, S91, S99 |
| 1.2 Agent SDK Construction and Hooks | S14, S15, S35, S36, S37, S38, S39, S40, S73 |
| 1.3 Agent Pattern Diagnosis | S30, S31, S33, S36, S40, S41, S63, S64, S65, S87, S89, S90, S95 |
| 2.1 Messages API Mechanics | S50, S51, S52, S53, S58, S60, S61, S70, S71, S73 |
| 2.2 Application Boundary and Surface Behavior | S10, S22, S41, S47, S48, S49, S50, S70, S74 |
| 2.3 Configuration and SDLC Integration | S10, S16, S20, S26, S27, S67, S68 |
| 2.4 Integration Resilience | S02, S03, S51, S52, S54, S56, S57 |
| 3.1 Claude Code Operation | S10, S12, S16, S17, S19, S20, S21, S22, S30, S31, S33 |
| 3.2 Claude Code Customization and Extension | S10, S11, S12, S13, S14, S15, S23, S24, S25, S26, S30 |
| 4.1 Evaluation Design | S61, S74, S75, S88, S90, S92 |
| 4.2 Failure-Mode Diagnosis | S52, S55, S56, S74, S75, S89, S92 |
| 5.1 Generation Mechanics and Model Options | S50, S58, S59, S62, S63, S66, S74 |
| 5.2 Model Tier Selection and Release Planning | S66, S67, S68, S69, S75, S92 |
| 5.3 Cost Diagnosis and Optimization | S60, S61, S62, S69 |
| 6.1 Context Management for Long-Running Sessions | S31, S33, S36, S40, S41, S63, S64, S65, S89, S95 |
| 6.2 Prompt Revision | S74, S75, S77 |
| 6.3 Structured Output and Defensive Parsing | S52, S70, S72 |
| 6.4 Grounding and Source Citation | S54, S55, S74, S76, S89, S96 |
| 7.1 Prompt Injection and Jailbreak Defense | S29, S38, S43, S77, S97 |
| 7.2 Deterministic Guardrails and Least Privilege | S14, S15, S17, S18, S37, S38, S43, S97 |
| 7.3 API Key and Credential Handling | S43, S78, S79 |
| 8.1 Tool Design and Response Shaping | S39, S71, S72, S73, S88, S98 |
| 8.2 MCP Server Development and Integration | S28, S44, S80, S81, S82, S83, S84, S85, S86 |
| 8.3 Capability Mechanism Selection | S11, S23, S28, S32, S39, S88, S93, S94 |

## 読み方の例外

取得した資料は、`fetch_sources.py` が種類ごとに読みやすい形にします（`docs/ccar-f/batches.md` の「7」）。記事と試験ガイドは通して読み、リファレンス（Markdown のドキュメント・仕様）は大きければ章ごとのファイルに分けます。
リファレンスの読み方を変えたいときだけ、この表に書きます（読み方は `通読` か `分割`）。書いたら `./dev py tools/fetch_sources.py --exam ccdv-f-2612 --index` で作り直します。

| 番号 | 読み方 | 理由 |
|---|---|---|
