# CCAR-P（2026/12/07 以降）公式資料の台帳

CCAR-P（試験ID `ccar-p-2612`）の自作の問題で根拠にする公式資料の一覧です（`AGENTS.md` の「3-1」）。
まとめ資料（`notes/`）と出題計画（`plan/`）では、資料をここの番号（`S10` など）で指します。番号は CCAR-F・CCDV-F 2612 の台帳とは別です。

- 取得：`./dev py tools/fetch_sources.py --exam ccar-p-2612`。この表の資料を `.cache/ccar-p-2612/sources/<番号>.<拡張子>` に保存し、取得日時・URL・ハッシュを `.cache/ccar-p-2612/sources/manifest.json` に記録します（git の管理対象外）。
  公式ドキュメントは Markdown 版を、試験ガイドは PDF とそのテキストを、記事は HTML から取り出した本文を保存します。
  取得すると、資料を種類ごとに読みやすい形にした `.cache/ccar-p-2612/sources/chunks/` と、その索引 `.cache/ccar-p-2612/sources/index/` も作ります。**資料は `chunks/` のファイルを索引から選んで読みます**（元のファイルは読みません。「読み方の例外」）。
- 資料を足すときは、この表に行を足してから取得し直します。番号は一度決めたら変えません（まとめ資料から参照するため）。資料が多いので、番号は3桁（S100 から）も使います。空いている番号は、近い種類の資料の番号の並びから使います。
- 正解の根拠は**試験ガイド（S01）が最優先**です。現行のドキュメントとの違いは `notes/` の「Guide vs current docs」に記録します。
- 古い版の試験ガイド（S02）は、範囲の違いを調べるときに見るだけで、根拠にしません。古い版の問題集（bajor）も根拠にしません。
- CCAR-F の試験ガイド（S03）は、CCAR-P の前提の範囲を確かめるために使います（S01 の「6」が、CCAR-F の範囲を前提の知識としているため）。
- 研究記事（anthropic.com/research の、エンジニアリング記事でないもの）は、ドキュメントに書かれていないスキル（評価の実験計画、偏り、人の監督など）の根拠にします（2026-12-14 にユーザーが決定）。
- スキルの番号は `docs/tasks/claude-004-ccar-p-2612-roadmap.md` の「2-1」です。

## 資料

### 試験ガイド

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S01 | Claude Certified Architect – Professional Exam Guide v1.1（2026/12/07 から有効） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf | 試験ガイド | すべて |
| S02 | Claude Certified Architect – Professional Exam Guide（古い版。2026/12/06 まで。表紙は「Version 1.1 · Effective November 2026」。比べるためだけ） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf | 試験ガイド | （根拠にしない） |
| S03 | Claude Certified Architect – Foundations Exam Guide v1.1（前提の範囲） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf | 試験ガイド | すべて |

### Claude API：モデル、費用、遅延

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S10 | Claude API: Models overview | https://platform.claude.com/docs/en/models/overview.md | Claude API | 1.6, 2.1 |
| S11 | Claude API: Choosing a model | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model.md | Claude API | 2.1, 3.3 |
| S12 | Claude API: Optimizing for cost and intelligence | https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence.md | Claude API | 1.5, 2.1, 4.6 |
| S13 | Claude API: Pricing | https://platform.claude.com/docs/en/about-claude/pricing.md | Claude API | 1.5, 2.4, 4.6 |
| S14 | Claude API: Model IDs and versioning | https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions.md | Claude API | 4.7 |
| S15 | Claude API: Model deprecations | https://platform.claude.com/docs/en/about-claude/model-deprecations.md | Claude API | 4.7, 6.1 |
| S16 | Claude API: Claude Opus 5.5 migration guide（移行の作業の例） | https://platform.claude.com/docs/en/models/opus-5-5/migration-guide.md | Claude API | 4.7 |
| S17 | Claude API: Reducing latency | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency.md | Claude API | 3.3, 4.6 |
| S18 | Claude API: Fast mode | https://platform.claude.com/docs/en/build-with-claude/fast-mode.md | Claude API | 2.1, 3.3 |
| S19 | Claude API: Batch processing | https://platform.claude.com/docs/en/build-with-claude/batch-processing.md | Claude API | 1.5, 3.3, 4.6 |

### Claude API：プロンプトとコンテキスト

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S20 | Claude API: Prompt engineering overview | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview.md | Claude API | 2.2, 2.3 |
| S21 | Claude API: Prompting best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md | Claude API | 2.2, 2.3 |
| S22 | Claude API: Structured outputs | https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md | Claude API | 2.3 |
| S23 | Claude API: Thinking | https://platform.claude.com/docs/en/build-with-claude/thinking.md | Claude API | 2.3, 2.6 |
| S24 | Claude API: Thinking steering and cost control | https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost.md | Claude API | 2.3, 2.6, 4.6 |
| S25 | Claude API: Effort | https://platform.claude.com/docs/en/build-with-claude/effort.md | Claude API | 2.6, 3.3 |
| S26 | Claude API: Prompt caching | https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md | Claude API | 2.4, 2.5, 4.6 |
| S27 | Claude API: Cache diagnostics | https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics.md | Claude API | 2.5, 4.6 |
| S28 | Claude API: Token counting | https://platform.claude.com/docs/en/build-with-claude/token-counting.md | Claude API | 2.4 |
| S29 | Claude API: Context windows | https://platform.claude.com/docs/en/build-with-claude/context-windows.md | Claude API | 2.4, 2.6, 3.7 |
| S30 | Claude API: Context editing | https://platform.claude.com/docs/en/build-with-claude/context-editing.md | Claude API | 2.6 |
| S31 | Claude API: Compaction | https://platform.claude.com/docs/en/build-with-claude/compaction.md | Claude API | 2.6 |
| S32 | Claude API: Memory tool | https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool.md | Claude API | 2.6 |
| S33 | Claude API: Agent Skills overview | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview.md | Claude API | 1.3, 2.5, 3.7 |
| S34 | Claude API: Agent Skills best practices | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md | Claude API | 2.5, 3.7 |
| S35 | Claude API: Skills for enterprise | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise.md | Claude API | 1.3, 5.2, 7.1 |
| S36 | Claude API: Skills in the API | https://platform.claude.com/docs/en/build-with-claude/skills-guide.md | Claude API | 2.5 |
| S37 | Claude API: Increase output consistency | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency.md | Claude API | 2.2, 2.3 |
| S38 | Claude API: Reduce hallucinations | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations.md | Claude API | 3.5, 4.5 |
| S39 | Claude API: Citations | https://platform.claude.com/docs/en/build-with-claude/citations.md | Claude API | 3.5, 4.1 |

### Claude API：統合と信頼性

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S40 | Claude API: Embeddings | https://platform.claude.com/docs/en/build-with-claude/embeddings.md | Claude API | 3.5 |
| S41 | Claude API: Search results | https://platform.claude.com/docs/en/build-with-claude/search-results.md | Claude API | 3.5 |
| S42 | Claude API: Define tools | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md | Claude API | 3.1 |
| S43 | Claude API: Manage tool context | https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context.md | Claude API | 3.1, 3.7 |
| S44 | Claude API: Tool search tool | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool.md | Claude API | 3.7 |
| S45 | Claude API: Programmatic tool calling | https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling.md | Claude API | 3.6, 3.7 |
| S46 | Claude API: MCP connector | https://platform.claude.com/docs/en/agents-and-tools/mcp-connector.md | Claude API | 3.6 |
| S47 | Claude API: Errors | https://platform.claude.com/docs/en/api/errors.md | Claude API | 3.8 |
| S48 | Claude API: Handle errors | https://platform.claude.com/docs/en/api/handle-errors.md | Claude API | 3.8 |
| S49 | Claude API: Rate limits | https://platform.claude.com/docs/en/api/rate-limits.md | Claude API | 3.8, 5.3 |
| S50 | Claude API: Refusals and fallback | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback.md | Claude API | 3.8 |
| S51 | Claude API: Stop reasons and fallback | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md | Claude API | 3.8, 4.5 |
| S52 | Claude API: Mitigate jailbreaks and prompt injections | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md | Claude API | 5.1, 5.2 |
| S53 | Claude API: Reduce prompt leak | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak.md | Claude API | 5.1 |
| S54 | Claude API: Define success criteria and build evaluations | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md | Claude API | 4.1, 4.2, 4.3, 4.4 |

### Claude API：提供面と管理

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S55 | Claude API: Amazon Bedrock (mantle) | https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock.md | Claude API | 1.6 |
| S56 | Claude API: Amazon Bedrock (runtime) | https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy.md | Claude API | 1.6 |
| S57 | Claude API: Claude models on Google Cloud | https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/overview.md | Claude API | 1.6 |
| S58 | Claude API: Microsoft Foundry | https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry.md | Claude API | 1.6 |
| S59 | Claude API: Claude Platform on AWS | https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws.md | Claude API | 1.6 |
| S60 | Claude API: API and data retention | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention.md | Claude API | 1.6, 5.5 |
| S61 | Claude API: Data residency | https://platform.claude.com/docs/en/manage-claude/data-residency.md | Claude API | 1.6, 5.5 |
| S62 | Claude API: Workspaces | https://platform.claude.com/docs/en/manage-claude/workspaces.md | Claude API | 3.2, 5.5 |
| S63 | Claude API: API keys | https://platform.claude.com/docs/en/manage-claude/api-keys.md | Claude API | 3.2 |
| S64 | Claude API: Workload identity federation | https://platform.claude.com/docs/en/manage-claude/workload-identity-federation.md | Claude API | 3.2 |
| S65 | Claude API: OpenTelemetry | https://platform.claude.com/docs/en/manage-claude/opentelemetry.md | Claude API | 3.4, 4.5 |
| S66 | Claude API: Usage and Cost Analytics API | https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api.md | Claude API | 3.4, 4.6 |
| S67 | Claude API: Spend Limits API | https://platform.claude.com/docs/en/manage-claude/spend-limits-api.md | Claude API | 5.3 |
| S68 | Claude API: Inference hooks | https://platform.claude.com/docs/en/manage-claude/inference-hooks.md | Claude API | 5.1 |

### Managed Agents

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S70 | Managed Agents: Overview | https://platform.claude.com/docs/en/managed-agents/overview.md | Managed Agents | 1.6 |
| S71 | Managed Agents: Choose an environment | https://platform.claude.com/docs/en/managed-agents/choosing-an-environment.md | Managed Agents | 1.6 |
| S72 | Managed Agents: Self-hosted overview | https://platform.claude.com/docs/en/managed-agents/self-hosted.md | Managed Agents | 1.6 |
| S73 | Managed Agents: Self-hosted data and access | https://platform.claude.com/docs/en/managed-agents/self-hosted-data-and-access.md | Managed Agents | 1.6, 5.5 |
| S74 | Managed Agents: Amazon Bedrock | https://platform.claude.com/docs/en/managed-agents/amazon-bedrock.md | Managed Agents | 1.6 |
| S75 | Managed Agents: Permission policies | https://platform.claude.com/docs/en/managed-agents/permission-policies.md | Managed Agents | 3.1, 5.4 |
| S76 | Managed Agents: Authenticate with vaults | https://platform.claude.com/docs/en/managed-agents/vaults.md | Managed Agents | 3.2 |
| S77 | Managed Agents: Inspect and track usage | https://platform.claude.com/docs/en/managed-agents/session-observability.md | Managed Agents | 3.4 |
| S78 | Managed Agents: Multiagent orchestration | https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration.md | Managed Agents | 1.4, 3.6 |
| S79 | Managed Agents: Risks and boundaries | https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks.md | Managed Agents | 5.1, 5.3 |

### Agent SDK

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S80 | Agent SDK: Overview | https://code.claude.com/docs/en/agent-sdk/overview.md | Agent SDK | 1.6, 7.2 |
| S81 | Agent SDK: Hosting | https://code.claude.com/docs/en/agent-sdk/hosting.md | Agent SDK | 1.6 |
| S82 | Agent SDK: Secure deployment | https://code.claude.com/docs/en/agent-sdk/secure-deployment.md | Agent SDK | 3.1, 3.2, 5.2 |
| S83 | Agent SDK: Permissions | https://code.claude.com/docs/en/agent-sdk/permissions.md | Agent SDK | 3.1, 7.2 |
| S84 | Agent SDK: Handle approvals and user input | https://code.claude.com/docs/en/agent-sdk/user-input.md | Agent SDK | 5.4 |
| S85 | Agent SDK: Subagents in the SDK | https://code.claude.com/docs/en/agent-sdk/subagents.md | Agent SDK | 1.4, 7.2 |
| S86 | Agent SDK: Observability with OpenTelemetry | https://code.claude.com/docs/en/agent-sdk/observability.md | Agent SDK | 3.4, 4.5 |
| S87 | Agent SDK: Track cost and usage | https://code.claude.com/docs/en/agent-sdk/cost-tracking.md | Agent SDK | 4.6 |
| S88 | Agent SDK: Work with sessions | https://code.claude.com/docs/en/agent-sdk/sessions.md | Agent SDK | 1.6, 2.6 |
| S89 | Agent SDK: Persist sessions to external storage | https://code.claude.com/docs/en/agent-sdk/session-storage.md | Agent SDK | 1.6 |

### Claude Code

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S100 | Claude Code: Enterprise deployment overview | https://code.claude.com/docs/en/third-party-integrations.md | Claude Code | 1.6, 7.1 |
| S101 | Claude Code: Claude Code on Amazon Bedrock | https://code.claude.com/docs/en/amazon-bedrock.md | Claude Code | 1.6 |
| S102 | Claude Code: Claude Code on Google Cloud's Agent Platform | https://code.claude.com/docs/en/google-vertex-ai.md | Claude Code | 1.6 |
| S103 | Claude Code: Claude Code on Microsoft Foundry | https://code.claude.com/docs/en/microsoft-foundry.md | Claude Code | 1.6 |
| S104 | Claude Code: Settings files and precedence | https://code.claude.com/docs/en/settings.md | Claude Code | 7.1, 7.2 |
| S105 | Claude Code: Deploy managed settings | https://code.claude.com/docs/en/managed-settings.md | Claude Code | 7.1 |
| S106 | Claude Code: Configure server-managed settings | https://code.claude.com/docs/en/server-managed-settings.md | Claude Code | 7.1 |
| S107 | Claude Code: Choose a permission mode | https://code.claude.com/docs/en/permission-modes.md | Claude Code | 7.2 |
| S108 | Claude Code: Configure permissions | https://code.claude.com/docs/en/permissions.md | Claude Code | 3.1, 7.2 |
| S109 | Claude Code: Configure auto mode | https://code.claude.com/docs/en/auto-mode-config.md | Claude Code | 7.2 |
| S110 | Claude Code: Hooks reference | https://code.claude.com/docs/en/hooks.md | Claude Code | 7.1, 7.2 |
| S111 | Claude Code: Automate actions with hooks | https://code.claude.com/docs/en/hooks-guide.md | Claude Code | 7.2, 7.3 |
| S112 | Claude Code: Create custom subagents | https://code.claude.com/docs/en/sub-agents.md | Claude Code | 3.1, 7.2 |
| S113 | Claude Code: Run Claude Code programmatically | https://code.claude.com/docs/en/headless.md | Claude Code | 7.2 |
| S114 | Claude Code: GitHub Actions | https://code.claude.com/docs/en/github-actions.md | Claude Code | 7.2, 7.3 |
| S115 | Claude Code: Plugins overview | https://code.claude.com/docs/en/plugins/overview.md | Claude Code | 7.1 |
| S116 | Claude Code: Create a marketplace | https://code.claude.com/docs/en/plugins/create-marketplace.md | Claude Code | 7.1 |
| S117 | Claude Code: Manage plugins for your organization | https://code.claude.com/docs/en/plugins/org.md | Claude Code | 7.1 |
| S118 | Claude Code: Plugin security and trust | https://code.claude.com/docs/en/plugins/security.md | Claude Code | 5.2, 5.3, 7.1 |
| S119 | Claude Code: Control MCP server access for your organization | https://code.claude.com/docs/en/managed-mcp.md | Claude Code | 3.1, 7.1 |
| S120 | Claude Code: Security | https://code.claude.com/docs/en/security.md | Claude Code | 5.2, 7.3 |
| S121 | Claude Code: Monitoring | https://code.claude.com/docs/en/monitoring-usage.md | Claude Code | 3.4 |
| S122 | Claude Code: Data usage | https://code.claude.com/docs/en/data-usage.md | Claude Code | 5.5 |
| S123 | Claude Code: Zero data retention | https://code.claude.com/docs/en/zero-data-retention.md | Claude Code | 5.5 |
| S124 | Claude Code: Code Review | https://code.claude.com/docs/en/code-review.md | Claude Code | 7.3 |
| S125 | Claude Code: Bash sandboxing overview | https://code.claude.com/docs/en/sandboxing.md | Claude Code | 7.1, 7.2 |

### MCP

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S130 | MCP specification 2026-07-28: Authorization | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/index.md | MCP | 3.2 |
| S131 | MCP specification 2026-07-28: Authorization security considerations | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations.md | MCP | 3.2 |
| S132 | MCP: Security best practices | https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md | MCP | 3.2, 5.2 |
| S133 | MCP specification 2026-07-28: Transports | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md | MCP | 3.6 |
| S134 | MCP specification 2026-07-28: Tools | https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md | MCP | 3.1, 5.2 |

### 記事（エンジニアリング記事と研究記事）

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S140 | Anthropic: Building effective agents | https://www.anthropic.com/research/building-effective-agents | 記事 | 1.3, 1.4 |
| S141 | Anthropic: How we built our multi-agent research system | https://www.anthropic.com/research/multi-agent-research-system | 記事 | 1.4, 4.5 |
| S142 | Anthropic: Effective context engineering for AI agents | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 記事 | 2.4, 2.6, 3.7 |
| S143 | Anthropic: Writing effective tools for agents | https://www.anthropic.com/research/writing-tools-for-agents | 記事 | 3.1, 3.7 |
| S144 | Anthropic: Equipping agents with Agent Skills | https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills | 記事 | 1.3, 2.5, 3.7 |
| S145 | Anthropic: Code execution with MCP | https://www.anthropic.com/research/code-execution-with-mcp | 記事 | 3.6, 3.7 |
| S146 | Anthropic: Contextual retrieval in AI systems | https://www.anthropic.com/research/contextual-retrieval | 記事 | 3.5 |
| S147 | Anthropic: Effective harnesses for long-running agents | https://www.anthropic.com/research/effective-harnesses-for-long-running-agents | 記事 | 2.6 |
| S148 | Anthropic: Scaling Managed Agents with stable interfaces | https://www.anthropic.com/research/managed-agents | 記事 | 1.6 |
| S149 | Anthropic: Demystifying evals for AI agents | https://www.anthropic.com/research/demystifying-evals-for-ai-agents | 記事 | 4.1, 4.2, 4.3, 4.4 |
| S150 | Anthropic: A statistical approach to model evaluations | https://www.anthropic.com/research/statistical-approach-to-model-evals | 研究記事 | 4.4 |
| S151 | Anthropic: Infrastructure noise in agentic coding evals | https://www.anthropic.com/research/infrastructure-noise | 記事 | 4.4 |
| S152 | Anthropic: A postmortem of three recent issues | https://www.anthropic.com/research/a-postmortem-of-three-recent-issues | 記事 | 3.4, 4.5 |
| S153 | Anthropic: Evaluating discrimination in language model decisions | https://www.anthropic.com/research/evaluating-and-mitigating-discrimination-in-language-model-decisions | 研究記事 | 5.6 |
| S154 | Anthropic: Trustworthy agents in practice | https://www.anthropic.com/research/trustworthy-agents | 研究記事 | 1.1, 5.1, 5.4 |
| S155 | Anthropic: Measuring AI agent autonomy in practice | https://www.anthropic.com/research/measuring-agent-autonomy | 研究記事 | 1.1, 5.4 |
| S156 | Anthropic: How AI agents shape experts' judgment calls | https://www.anthropic.com/research/agents-judgment-calls | 研究記事 | 1.1, 7.3 |
| S157 | Anthropic: Mitigating prompt injections in browser use | https://www.anthropic.com/research/prompt-injection-defenses | 研究記事 | 5.2 |
| S158 | Anthropic: How we contain Claude across products | https://www.anthropic.com/research/how-we-contain-claude | 記事 | 5.1, 5.3 |
| S159 | Anthropic: How we built Claude Code auto mode | https://www.anthropic.com/research/claude-code-auto-mode | 記事 | 7.2 |
| S160 | Anthropic: How AI assistance impacts the formation of coding skills | https://www.anthropic.com/research/AI-assistance-coding-skills | 研究記事 | 7.3 |
| S161 | Anthropic: Claude Code best practices | https://www.anthropic.com/research/claude-code-best-practices | 記事 | 7.1, 7.2, 7.3 |
| S162 | Anthropic: Evaluating and Mitigating Discrimination in Language Model Decisions（Policy Memo。S153 の本文） | https://assets.claude.com/f0dfb70b9b309d7c52845f73da8d964140669ff7.pdf | 研究記事 | 5.6 |
| S163 | Anthropic: Building strong safety evaluations | https://www.anthropic.com/research/building-strong-safety-evaluations | 研究記事 | 4.3, 4.4 |
| S164 | Anthropic: Bloom: automated behavioral evaluations | https://www.anthropic.com/research/bloom | 研究記事 | 4.3 |
| S165 | Claude API: Handle tool calls | https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls.md | Claude API | 3.4, 3.1 |

## スキルごとの資料

試験ガイド（S01）は、すべてのスキルの根拠です（下の表では省略）。前提の範囲を確かめるときは S03 も見ます。
まとめ資料を書くときに資料が足りなければ、公式資料から探して台帳に足します。公式資料に直接の記述がない点は、ガイドだけを根拠にし、まとめ資料にそう書きます。

| スキル | 資料 |
|---|---|
| 1.1 Task Delegation Between Claude and Humans | S140, S154, S155, S156 |
| 1.2 End-to-End Architecture Evaluation | S49, S62, S82, S140, S142 |
| 1.3 Architectural Pattern Selection | S33, S35, S140, S144 |
| 1.4 Orchestrator and Subagent Decomposition | S78, S85, S140, S141 |
| 1.5 Value-Based Architectural Decisions | S12, S13, S19 |
| 1.6 Deployment Surface and Agent Runtime Selection | S10, S55, S56, S57, S58, S59, S60, S61, S70, S71, S72, S73, S74, S80, S81, S88, S89, S100, S101, S102, S103, S148 |
| 2.1 Model Tier Selection | S10, S11, S12, S18 |
| 2.2 System Prompt Diagnosis and Revision | S20, S21, S37 |
| 2.3 Prompting Technique Selection | S20, S21, S22, S23, S24, S37 |
| 2.4 Context Composition and Token Economics | S13, S26, S28, S29, S142 |
| 2.5 Cache Breakpoints and Reusable Packaging | S26, S27, S33, S34, S36, S144 |
| 2.6 Reasoning Effort and Context Lifecycle | S23, S24, S25, S29, S30, S31, S32, S88, S142, S147 |
| 3.1 Least-Privilege Tool Configuration | S42, S43, S75, S82, S83, S108, S112, S119, S134, S143 |
| 3.2 Authentication and Authorization Posture | S62, S63, S64, S76, S82, S130, S131, S132 |
| 3.3 Relieving the Binding Performance Constraint | S11, S17, S18, S19, S25 |
| 3.4 Instrumentation and Monitoring Gaps | S65, S66, S77, S86, S121, S152 |
| 3.5 Retrieval Architecture Selection | S38, S39, S40, S41, S146 |
| 3.6 Connection Mechanism Selection | S45, S46, S78, S133, S145 |
| 3.7 Progressive Discovery vs. Monolithic Context Loading | S29, S33, S34, S43, S44, S45, S142, S143, S144, S145 |
| 3.8 Production Reliability Controls | S47, S48, S49, S50, S51 |
| 4.1 Evaluation Coverage Gaps | S39, S54, S149 |
| 4.2 Deriving Evaluations from Business Processes | S54, S149 |
| 4.3 LLM-as-Judge Design and Bias | S54, S149, S163, S164 |
| 4.4 Experimental Design for Configuration Comparison | S54, S149, S150, S151, S163 |
| 4.5 Root-Cause Isolation from Logs and Traces | S38, S51, S65, S86, S141, S152 |
| 4.6 Cost and Latency Optimization | S12, S13, S17, S19, S24, S26, S27, S66, S87 |
| 4.7 Model Version Migration | S14, S15, S16 |
| 5.1 Guardrail Placement | S52, S53, S68, S79, S154, S158 |
| 5.2 Prompt Injection Surface and Controls | S35, S52, S82, S118, S120, S132, S134, S157 |
| 5.3 Risk Assessment and Ranking | S49, S67, S79, S118, S158 |
| 5.4 Human-in-the-Loop Checkpoints | S75, S84, S154, S155 |
| 5.5 Architectural Controls for Compliance Obligations | S60, S61, S62, S73, S122, S123 |
| 5.6 Bias Source Identification and Mitigation | S153, S162 |
| 6.1 Unsupportable Commitments in Requirements and SLAs | S15, S49 |
| 6.2 Architecture Decision Records | （ガイドだけ。工程2で探す） |
| 6.3 Operational Handoff Completeness | （ガイドだけ。工程2で探す） |
| 7.1 Packaging and Distributing Claude Code Workflows | S35, S100, S104, S105, S106, S110, S115, S116, S117, S118, S119, S125, S161 |
| 7.2 Agent SDK and Claude Code Configuration | S80, S83, S85, S104, S107, S108, S109, S110, S111, S112, S113, S114, S125, S159, S161 |
| 7.3 Accountability for AI-Generated Code | S111, S114, S120, S124, S156, S160, S161 |

## 読み方の例外

取得した資料は、`fetch_sources.py` が種類ごとに読みやすい形にします（`docs/ccar-f/batches.md` の「7」）。記事と試験ガイドは通して読み、リファレンス（Markdown のドキュメント・仕様）は大きければ章ごとのファイルに分けます。
リファレンスの読み方を変えたいときだけ、この表に書きます（読み方は `通読` か `分割`）。書いたら `./dev py tools/fetch_sources.py --exam ccar-p-2612 --index` で作り直します。

| 番号 | 読み方 | 理由 |
|---|---|---|
