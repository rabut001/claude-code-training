# Claude Certified Developer – Professional（`ccdv-p`）：公式資料の台帳

- 作り方、取得、読み方は `docs/authoring/sources.md`
- まとめ資料と計画では、資料をここの番号で指す。番号は、一度決めたら変えない
- 正解の根拠は試験ガイド（S01）が最優先

## 資料

### 試験ガイド

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S01 | Claude Certified Developer – Professional Exam Guide v1.0（2026年11月から有効） | https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1798161300/Claude_Certified_Developer-Professional_Exam_Guide.pdf | 試験ガイド | すべて |
| S02 | Claude Certified Developer – Foundations Exam Guide v1.1（2026/12/07 から有効。前提の範囲。サンプルを避けるためにも見る） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf | 試験ガイド | — |
| S03 | Claude Certified Architect – Professional Exam Guide v1.1（2026/12/07 から有効。サンプルを避けるためだけ） | https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf | 試験ガイド | — |

S01 は 2026-12-26 に、ユーザーが資格ページから URL を受け取り、そこから取得した。

### Claude API：信頼性、上限、応答の終わり方

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S10 | Claude API: Errors | https://platform.claude.com/docs/en/api/errors.md | Claude API | 2.1, 2.2, 4.1 |
| S11 | Claude API: Handle errors | https://platform.claude.com/docs/en/api/handle-errors.md | Claude API | 2.1 |
| S12 | Claude API: Rate limits | https://platform.claude.com/docs/en/api/rate-limits.md | Claude API | 2.1, 2.2 |
| S13 | Claude API: Service tiers | https://platform.claude.com/docs/en/api/service-tiers.md | Claude API | 2.2 |
| S14 | Claude API: Handling stop reasons | https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md | Claude API | 2.1, 4.1 |
| S15 | Claude API: Refusals and fallback | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback.md | Claude API | 2.1, 4.1, 7.1 |
| S16 | Claude API: Server-side fallback | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback.md | Claude API | 2.1 |
| S17 | Claude API: Client-side fallback | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/client-side-fallback.md | Claude API | 2.1 |
| S18 | Claude API: Refusal responses | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/responses.md | Claude API | 2.1, 2.2, 4.1 |
| S19 | Claude API: Fallback models | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models.md | Claude API | 2.1 |
| S20 | Claude API: Handle streaming refusals | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals.md | Claude API | 4.1, 7.1 |
| S21 | Claude API: Batch processing | https://platform.claude.com/docs/en/build-with-claude/batch-processing.md | Claude API | 2.2, 6.1 |
| S22 | Claude API: Retrying refused batch requests | https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/examples/retrying-refused-batch-requests.md | Claude API | 2.2 |
| S23 | Claude API: Rate Limits API | https://platform.claude.com/docs/en/manage-claude/rate-limits-api.md | Claude API | 2.2 |
| S24 | Claude API: Streaming messages | https://platform.claude.com/docs/en/build-with-claude/streaming.md | Claude API | 2.1, 6.2 |
| S25 | Claude API: Build with Claude: features overview（提供面ごとの対応の表） | https://platform.claude.com/docs/en/build-with-claude/overview.md | Claude API | 2.1, 2.3 |
| S26 | Claude API: Resumable Messages | https://platform.claude.com/docs/en/build-with-claude/resumption.md | Claude API | 2.1 |
| S29 | Claude API: Claude models on Google Cloud (Google managed)（地域の endpoint） | https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed.md | Claude API | 2.1 |

### Claude API：モデル、版、提供面、費用

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S30 | Claude API: Models overview | https://platform.claude.com/docs/en/models/overview.md | Claude API | 6.1 |
| S31 | Claude API: Choosing a model | https://platform.claude.com/docs/en/about-claude/models/choosing-a-model.md | Claude API | 1.3, 6.1 |
| S32 | Claude API: Optimizing for cost and intelligence | https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence.md | Claude API | 1.3, 2.2, 2.3, 6.1, 6.2 |
| S33 | Claude API: Pricing | https://platform.claude.com/docs/en/about-claude/pricing.md | Claude API | 6.1 |
| S34 | Claude API: Model IDs and versioning | https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions.md | Claude API | 2.3 |
| S35 | Claude API: Model deprecations | https://platform.claude.com/docs/en/about-claude/model-deprecations.md | Claude API | 2.3 |
| S36 | Claude API: Claude Opus 5.6 migration guide（移行の作業の例） | https://platform.claude.com/docs/en/models/opus-5-6/migration-guide.md | Claude API | 2.3 |
| S37 | Claude API: Upgrade between model versions | https://platform.claude.com/docs/en/about-claude/models/migration-guide.md | Claude API | 2.3 |
| S38 | Claude API: Amazon Bedrock | https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock.md | Claude API | 2.1, 2.3 |
| S39 | Claude API: Claude models on Google Cloud | https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/overview.md | Claude API | 2.1, 2.3 |
| S40 | Claude API: Microsoft Foundry | https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry.md | Claude API | 2.1, 2.3 |
| S41 | Claude API: Claude Platform on AWS | https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws.md | Claude API | 2.1, 2.3 |
| S42 | Claude API: Usage and Cost Analytics API | https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api.md | Claude API | 3.1, 3.2, 6.1 |
| S43 | Claude API: Usage and Cost API (legacy) | https://platform.claude.com/docs/en/manage-claude/usage-cost-api.md | Claude API | 3.2, 6.1 |
| S44 | Claude API: Spend Limits API | https://platform.claude.com/docs/en/manage-claude/spend-limits-api.md | Claude API | 2.2, 6.1 |

### Claude API：コンテキスト、キャッシュ、遅延、ツール

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S45 | Claude API: Context windows | https://platform.claude.com/docs/en/build-with-claude/context-windows.md | Claude API | 1.4, 2.1, 2.4 |
| S46 | Claude API: Compaction | https://platform.claude.com/docs/en/build-with-claude/compaction.md | Claude API | 1.4, 2.1 |
| S47 | Claude API: Threshold compaction | https://platform.claude.com/docs/en/build-with-claude/compaction-threshold.md | Claude API | 1.4 |
| S48 | Claude API: Context editing | https://platform.claude.com/docs/en/build-with-claude/context-editing.md | Claude API | 1.4, 2.1 |
| S49 | Claude API: Memory tool | https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool.md | Claude API | 1.2, 1.4 |
| S50 | Claude API: Mid-conversation messages | https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages.md | Claude API | 1.4 |
| S79 | Claude API: Prefix checks on thinking blocks | https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks.md | Claude API | 1.4, 2.3 |
| S51 | Claude API: Prompt caching | https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md | Claude API | 1.4, 2.2, 6.1, 6.2 |
| S52 | Claude API: Cache diagnostics | https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics.md | Claude API | 3.1, 6.1 |
| S53 | Claude API: Tool search tool | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool.md | Claude API | 1.4 |
| S54 | Claude API: Manage tool context | https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context.md | Claude API | 1.4 |
| S55 | Claude API: Programmatic tool calling | https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling.md | Claude API | 1.4 |
| S56 | Claude API: Token counting | https://platform.claude.com/docs/en/build-with-claude/token-counting.md | Claude API | 2.2, 6.1 |
| S57 | Claude API: Effort | https://platform.claude.com/docs/en/build-with-claude/effort.md | Claude API | 6.1, 6.2 |
| S58 | Claude API: Reducing latency | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency.md | Claude API | 6.2 |
| S59 | Claude API: Fast mode | https://platform.claude.com/docs/en/build-with-claude/fast-mode.md | Claude API | 6.2 |
| S60 | Claude API: Parallel tool use | https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use.md | Claude API | 6.2 |
| S61 | Claude API: Advisor tool | https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool.md | Claude API | 6.1 |
| S62 | Claude API: Task budgets | https://platform.claude.com/docs/en/build-with-claude/task-budgets.md | Claude API | 6.1 |
| S63 | Claude API: Handle tool calls | https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls.md | Claude API | 4.1 |
| S64 | Claude API: MCP connector | https://platform.claude.com/docs/en/agents-and-tools/mcp-connector.md | Claude API | 2.3 |
| S65 | Claude API: Skills for enterprise | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise.md | Claude API | 2.3, 7.2, 8.4 |

### Claude API：検索と根拠づけ、評価、守り

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S66 | Claude API: Embeddings | https://platform.claude.com/docs/en/build-with-claude/embeddings.md | Claude API | 2.4 |
| S67 | Claude API: Search results | https://platform.claude.com/docs/en/build-with-claude/search-results.md | Claude API | 2.4 |
| S68 | Claude API: Citations | https://platform.claude.com/docs/en/build-with-claude/citations.md | Claude API | 2.4, 3.1 |
| S69 | Claude API: Reduce hallucinations | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations.md | Claude API | 2.4, 4.1 |
| S70 | Claude API: Customer support agent（使い方の例） | https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat.md | Claude API | 2.4, 5.3 |
| S71 | Claude API: Legal summarization（使い方の例） | https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization.md | Claude API | 2.4 |
| S72 | Claude API: Define success criteria and build evaluations | https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md | Claude API | 5.1, 5.2, 5.3 |
| S73 | Claude API: Prompting best practices | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md | Claude API | 1.1, 2.4 |
| S74 | Claude API: Mitigate jailbreaks and prompt injections | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md | Claude API | 7.1, 7.2 |
| S75 | Claude API: Inference hooks | https://platform.claude.com/docs/en/manage-claude/inference-hooks.md | Claude API | 7.1 |
| S76 | Claude API: Configure Inference hooks | https://platform.claude.com/docs/en/manage-claude/inference-hooks-configuration.md | Claude API | 2.1, 7.1 |

### Claude API：計測、認証、データの管理

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S80 | Claude API: OpenTelemetry tracing for the Claude API | https://platform.claude.com/docs/en/manage-claude/opentelemetry.md | Claude API | 3.1, 3.3 |
| S81 | Claude API: Set up OpenTelemetry with the Claude API | https://platform.claude.com/docs/en/manage-claude/opentelemetry/api.md | Claude API | 3.1 |
| S82 | Claude API: Set up OpenTelemetry with the Anthropic SDK | https://platform.claude.com/docs/en/manage-claude/opentelemetry/sdk.md | Claude API | 3.1 |
| S83 | Claude API: Workspaces | https://platform.claude.com/docs/en/manage-claude/workspaces.md | Claude API | 2.2, 7.3 |
| S84 | Claude API: Developer API keys | https://platform.claude.com/docs/en/manage-claude/api-keys.md | Claude API | 7.3 |
| S85 | Claude API: Authentication | https://platform.claude.com/docs/en/manage-claude/authentication.md | Claude API | 7.3 |
| S86 | Claude API: Workload identity federation | https://platform.claude.com/docs/en/manage-claude/workload-identity-federation.md | Claude API | 7.3 |
| S87 | Claude API: API and data retention | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention.md | Claude API | 3.1 |
| S88 | Claude API: Data residency | https://platform.claude.com/docs/en/manage-claude/data-residency.md | Claude API | 2.1 |
| S89 | Claude API: Compliance Activity Feed | https://platform.claude.com/docs/en/manage-claude/compliance-activity-feed.md | Claude API | 7.3 |

### Managed Agents

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S90 | Managed Agents: Overview | https://platform.claude.com/docs/en/managed-agents/overview.md | Managed Agents | 1.3 |
| S91 | Managed Agents: Agent setup（版） | https://platform.claude.com/docs/en/managed-agents/agent-setup.md | Managed Agents | 2.3 |
| S92 | Managed Agents: Start a session | https://platform.claude.com/docs/en/managed-agents/sessions.md | Managed Agents | 1.2, 2.3 |
| S93 | Managed Agents: Session operations | https://platform.claude.com/docs/en/managed-agents/session-operations.md | Managed Agents | 1.2 |
| S94 | Managed Agents: Inspect and track usage | https://platform.claude.com/docs/en/managed-agents/session-observability.md | Managed Agents | 3.1 |
| S95 | Managed Agents: Multiagent orchestration | https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration.md | Managed Agents | 1.1 |
| S96 | Managed Agents: Memory stores | https://platform.claude.com/docs/en/managed-agents/memory.md | Managed Agents | 1.4, 7.2 |
| S97 | Managed Agents: Define outcomes | https://platform.claude.com/docs/en/managed-agents/define-outcomes.md | Managed Agents | 5.2, 8.3 |
| S98 | Managed Agents: Session budgets | https://platform.claude.com/docs/en/managed-agents/budgets.md | Managed Agents | 6.1, 8.3 |
| S99 | Managed Agents: Permission policies | https://platform.claude.com/docs/en/managed-agents/permission-policies.md | Managed Agents | 1.1, 7.1 |
| S100 | Managed Agents: Authenticate with vaults | https://platform.claude.com/docs/en/managed-agents/vaults.md | Managed Agents | 2.3, 7.3 |
| S101 | Managed Agents: Subscribe to webhooks | https://platform.claude.com/docs/en/managed-agents/webhooks.md | Managed Agents | 8.3 |
| S102 | Managed Agents: Scheduled deployments | https://platform.claude.com/docs/en/managed-agents/scheduled-deployments.md | Managed Agents | 8.3 |
| S103 | Managed Agents: Secure your deployment | https://platform.claude.com/docs/en/managed-agents/secure-deployment.md | Managed Agents | 2.3, 7.2 |
| S104 | Managed Agents: Risks and boundaries | https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks.md | Managed Agents | 7.1, 7.2 |
| S105 | Managed Agents: Review and monitor sessions | https://platform.claude.com/docs/en/managed-agents/secure-deployment-monitoring.md | Managed Agents | 3.2, 7.3 |
| S106 | Managed Agents: Agent identity (self-hosted) | https://platform.claude.com/docs/en/managed-agents/self-hosted/agent-identity.md | Managed Agents | 7.3 |
| S107 | Managed Agents: Migration（モデルと版の移し方） | https://platform.claude.com/docs/en/managed-agents/migration.md | Managed Agents | 2.3 |

### Agent SDK

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S110 | Agent SDK: Overview | https://code.claude.com/docs/en/agent-sdk/overview.md | Agent SDK | 1.3 |
| S111 | Agent SDK: How the agent loop works | https://code.claude.com/docs/en/agent-sdk/agent-loop.md | Agent SDK | 1.4, 4.1 |
| S112 | Agent SDK: Work with sessions | https://code.claude.com/docs/en/agent-sdk/sessions.md | Agent SDK | 1.2 |
| S113 | Agent SDK: Persist sessions to external storage | https://code.claude.com/docs/en/agent-sdk/session-storage.md | Agent SDK | 1.2 |
| S114 | Agent SDK: Rewind file changes with checkpointing | https://code.claude.com/docs/en/agent-sdk/file-checkpointing.md | Agent SDK | 1.2 |
| S115 | Agent SDK: Subagents in the SDK | https://code.claude.com/docs/en/agent-sdk/subagents.md | Agent SDK | 1.1 |
| S116 | Agent SDK: Hosting the Agent SDK | https://code.claude.com/docs/en/agent-sdk/hosting.md | Agent SDK | 1.2, 2.2 |
| S117 | Agent SDK: Observability with OpenTelemetry | https://code.claude.com/docs/en/agent-sdk/observability.md | Agent SDK | 3.1, 3.3 |
| S118 | Agent SDK: Track cost and usage | https://code.claude.com/docs/en/agent-sdk/cost-tracking.md | Agent SDK | 6.1 |
| S119 | Agent SDK: Configure permissions | https://code.claude.com/docs/en/agent-sdk/permissions.md | Agent SDK | 7.1, 7.3 |
| S120 | Agent SDK: Intercept and control agent behavior with hooks | https://code.claude.com/docs/en/agent-sdk/hooks.md | Agent SDK | 7.1 |
| S121 | Agent SDK: Handle approvals and user input | https://code.claude.com/docs/en/agent-sdk/user-input.md | Agent SDK | 1.1, 7.1 |
| S122 | Agent SDK: Securely deploying AI agents | https://code.claude.com/docs/en/agent-sdk/secure-deployment.md | Agent SDK | 7.1, 7.2, 7.3 |

### Claude Code：並べて動かす、無人で動かす、レビュー

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S130 | Claude Code: Run agents in parallel | https://code.claude.com/docs/en/agents.md | Claude Code | 8.1 |
| S131 | Claude Code: Agent teams | https://code.claude.com/docs/en/agent-teams.md | Claude Code | 1.1, 8.1 |
| S132 | Claude Code: Dynamic workflows | https://code.claude.com/docs/en/workflows.md | Claude Code | 8.1 |
| S133 | Claude Code: Run parallel sessions with worktrees | https://code.claude.com/docs/en/worktrees.md | Claude Code | 8.1 |
| S134 | Claude Code: Keep Claude working toward a goal | https://code.claude.com/docs/en/goal.md | Claude Code | 8.3 |
| S135 | Claude Code: Automate work with scheduled tasks (routines) | https://code.claude.com/docs/en/routines.md | Claude Code | 8.3 |
| S136 | Claude Code: Push events into a running session with channels | https://code.claude.com/docs/en/channels.md | Claude Code | 8.3 |
| S137 | Claude Code: Run Claude Code programmatically | https://code.claude.com/docs/en/headless.md | Claude Code | 8.3 |
| S138 | Claude Code: GitHub Actions | https://code.claude.com/docs/en/github-actions.md | Claude Code | 8.3 |
| S139 | Claude Code: PR Steward | https://code.claude.com/docs/en/pr-steward.md | Claude Code | 8.3 |
| S140 | Claude Code: Code Review | https://code.claude.com/docs/en/code-review.md | Claude Code | 8.2 |
| S141 | Claude Code: Customize Code Review | https://code.claude.com/docs/en/code-review-customize.md | Claude Code | 8.2 |
| S142 | Claude Code: Test and tune code review with /eval-builder | https://code.claude.com/docs/en/eval-builder.md | Claude Code | 8.2 |
| S143 | Claude Code: Claude Approvals | https://code.claude.com/docs/en/approvals.md | Claude Code | 8.2 |
| S144 | Claude Code: Set up Claude Approvals（observe mode） | https://code.claude.com/docs/en/approvals-setup.md | Claude Code | 8.2 |
| S145 | Claude Code: Claude Approvals and your GitHub rules | https://code.claude.com/docs/en/approvals-github-rules.md | Claude Code | 8.2 |
| S146 | Claude Code: Best practices for Claude Code | https://code.claude.com/docs/en/best-practices.md | Claude Code | 8.1, 8.2 |
| S147 | Claude Code: Create custom subagents | https://code.claude.com/docs/en/sub-agents.md | Claude Code | 1.1 |

### Claude Code：組織での設定、計測、守り

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S150 | Claude Code: Set up Claude Code for your organization | https://code.claude.com/docs/en/admin-setup.md | Claude Code | 8.4 |
| S151 | Claude Code: Deploy managed settings | https://code.claude.com/docs/en/managed-settings.md | Claude Code | 8.4 |
| S152 | Claude Code: Configure server-managed settings | https://code.claude.com/docs/en/server-managed-settings.md | Claude Code | 8.4 |
| S153 | Claude Code: Control MCP server access for your organization | https://code.claude.com/docs/en/managed-mcp.md | Claude Code | 7.2, 8.4 |
| S154 | Claude Code: Run Claude Code through a gateway | https://code.claude.com/docs/en/gateways.md | Claude Code | 8.4 |
| S155 | Claude Code: Claude apps gateway | https://code.claude.com/docs/en/claude-apps-gateway.md | Claude Code | 8.4 |
| S156 | Claude Code: Claude apps gateway spend limits | https://code.claude.com/docs/en/claude-apps-gateway-spend-limits.md | Claude Code | 6.1, 8.4 |
| S157 | Claude Code: Other LLM gateways | https://code.claude.com/docs/en/llm-gateway.md | Claude Code | 2.3, 8.4 |
| S158 | Claude Code: Roll out an LLM gateway | https://code.claude.com/docs/en/llm-gateway-rollout.md | Claude Code | 2.3, 8.4 |
| S159 | Claude Code: Gateway compatibility guide | https://code.claude.com/docs/en/llm-gateway-protocol.md | Claude Code | 2.3 |
| S160 | Claude Code: Monitoring | https://code.claude.com/docs/en/monitoring-usage.md | Claude Code | 3.1, 3.2, 3.3, 7.3, 8.4 |
| S161 | Claude Code: Track team usage with analytics | https://code.claude.com/docs/en/analytics.md | Claude Code | 8.1, 8.4 |
| S162 | Claude Code: Plugins overview | https://code.claude.com/docs/en/plugins/overview.md | Claude Code | 8.4 |
| S163 | Claude Code: Manage plugins for your organization | https://code.claude.com/docs/en/plugins/org.md | Claude Code | 8.4 |
| S164 | Claude Code: Plugin security and trust | https://code.claude.com/docs/en/plugins/security.md | Claude Code | 8.4 |
| S165 | Claude Code: Create a marketplace | https://code.claude.com/docs/en/plugins/create-marketplace.md | Claude Code | 8.4 |
| S166 | Claude Code: Test plugins with evals | https://code.claude.com/docs/en/plugin-evals.md | Claude Code | 5.1, 5.2, 8.4 |
| S167 | Claude Code: Hooks reference | https://code.claude.com/docs/en/hooks.md | Claude Code | 7.1 |
| S168 | Claude Code: Automate actions with hooks | https://code.claude.com/docs/en/hooks-guide.md | Claude Code | 7.1 |
| S169 | Claude Code: Configure permissions | https://code.claude.com/docs/en/permissions.md | Claude Code | 7.3, 8.4 |
| S170 | Claude Code: Choose a permission mode | https://code.claude.com/docs/en/permission-modes.md | Claude Code | 7.1, 8.3 |
| S171 | Claude Code: Bash sandboxing overview | https://code.claude.com/docs/en/sandboxing.md | Claude Code | 7.1 |
| S172 | Claude Code: Choose a sandbox environment | https://code.claude.com/docs/en/sandbox-environments.md | Claude Code | 7.1, 8.3 |
| S173 | Claude Code: Security | https://code.claude.com/docs/en/security.md | Claude Code | 7.2 |
| S174 | Claude Code: How Claude Code uses prompt caching | https://code.claude.com/docs/en/prompt-caching.md | Claude Code | 6.1 |
| S175 | Claude Code: Checkpointing | https://code.claude.com/docs/en/checkpointing.md | Claude Code | 1.2 |
| S176 | Claude Code: Feature availability | https://code.claude.com/docs/en/feature-availability.md | Claude Code | 2.3 |

### MCP（仕様は 2026-07-28 版）

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S180 | MCP specification 2026-07-28: Authorization | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/index.md | MCP | 2.3, 7.3 |
| S181 | MCP specification 2026-07-28: Authorization security considerations | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations.md | MCP | 7.2, 7.3 |
| S182 | MCP: Security best practices | https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md | MCP | 7.2 |
| S183 | MCP: Local server security | https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security.md | MCP | 7.2 |
| S184 | MCP specification 2026-07-28: Transports | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md | MCP | 2.3 |
| S185 | MCP specification 2026-07-28: Streamable HTTP | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http.md | MCP | 2.3 |
| S186 | MCP specification 2026-07-28: Tools | https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md | MCP | 2.3, 7.2 |
| S187 | MCP specification 2026-07-28: Protocol versioning | https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md | MCP | 2.3 |
| S188 | MCP specification 2026-07-28: Changelog | https://modelcontextprotocol.io/specification/2026-07-28/changelog.md | MCP | 2.3 |
| S189 | MCP specification 2026-07-28: Caching | https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching.md | MCP | 2.3 |
| S190 | MCP: Inspector: load testing | https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/load-testing.md | MCP | 2.3 |
| S191 | MCP: OAuth client credentials extension | https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials.md | MCP | 2.3, 7.3 |
| S192 | MCP: Enterprise-managed authorization extension | https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization.md | MCP | 2.3, 7.3 |
| S193 | MCP: Client best practices | https://modelcontextprotocol.io/docs/2026-07-28/develop/clients/client-best-practices.md | MCP | 1.4 |
| S194 | MCP: Registry: versioning | https://modelcontextprotocol.io/registry/versioning.md | MCP | 2.3 |

### 記事（エンジニアリング記事と研究記事）

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S200 | Anthropic: Building effective agents | https://www.anthropic.com/research/building-effective-agents | 記事 | 1.1, 1.3, 2.4 |
| S201 | Anthropic: How we built our multi-agent research system | https://www.anthropic.com/research/multi-agent-research-system | 記事 | 1.1, 1.2, 1.3, 2.4, 4.1 |
| S202 | Anthropic: Effective context engineering for AI agents | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 記事 | 1.4, 2.4 |
| S203 | Anthropic: Writing effective tools for agents | https://www.anthropic.com/research/writing-tools-for-agents | 記事 | 2.3 |
| S204 | Anthropic: Contextual retrieval in AI systems | https://www.anthropic.com/research/contextual-retrieval | 記事 | 2.4 |
| S205 | Anthropic: Demystifying evals for AI agents | https://www.anthropic.com/research/demystifying-evals-for-ai-agents | 記事 | 2.4, 3.2, 3.3, 4.2, 5.1, 5.2, 5.3 |
| S206 | Anthropic: A statistical approach to model evaluations | https://www.anthropic.com/research/statistical-approach-to-model-evals | 記事 | 5.1, 5.3 |
| S207 | Anthropic: Infrastructure noise in agentic coding evals | https://www.anthropic.com/research/infrastructure-noise | 記事 | 5.1 |
| S208 | Anthropic: A postmortem of three recent issues | https://www.anthropic.com/research/a-postmortem-of-three-recent-issues | 記事 | 2.3, 3.2, 4.1, 4.2 |
| S209 | Anthropic: An update on Claude Code quality reports | https://www.anthropic.com/research/april-23-postmortem | 記事 | 2.3, 3.2, 4.1, 4.2 |
| S210 | Anthropic: How we contain Claude across products | https://www.anthropic.com/research/how-we-contain-claude | 記事 | 7.1, 7.2 |
| S211 | Anthropic: How we built Claude Code auto mode | https://www.anthropic.com/research/claude-code-auto-mode | 記事 | 7.1 |
| S212 | Anthropic: Making Claude Code safer with sandboxing | https://www.anthropic.com/research/claude-code-sandboxing | 記事 | 7.1 |
| S213 | Anthropic: Mitigating prompt injections in browser use | https://www.anthropic.com/research/prompt-injection-defenses | 記事 | 7.2 |
| S214 | Anthropic: Trustworthy agents in practice | https://www.anthropic.com/research/trustworthy-agents | 記事 | 7.2 |
| S215 | Anthropic: Measuring AI agent autonomy in practice | https://www.anthropic.com/research/measuring-agent-autonomy | 記事 | 1.1, 8.2 |
| S216 | Anthropic: Effective harnesses for long-running agents | https://www.anthropic.com/research/effective-harnesses-for-long-running-agents | 記事 | 1.2 |
| S217 | Anthropic: Harness design for long-running apps | https://www.anthropic.com/research/harness-design-long-running-apps | 記事 | 1.2, 1.3 |
| S218 | Anthropic: Scaling Managed Agents with stable interfaces | https://www.anthropic.com/research/managed-agents | 記事 | 1.2, 1.3 |
| S219 | Anthropic: The components of agent memory | https://www.anthropic.com/research/components-of-agent-memory | 記事 | 1.4 |
| S220 | Anthropic: Building a C compiler with parallel Claudes | https://www.anthropic.com/research/building-c-compiler | 記事 | 8.1 |
| S221 | Anthropic: Migrating our Messages API to Rust | https://www.anthropic.com/research/migrating-api-to-rust | 記事 | 2.3, 4.2, 8.1 |
| S222 | Anthropic: Eval awareness in Opus 4.6 on BrowseComp | https://www.anthropic.com/research/eval-awareness-browsecomp | 記事 | 5.1 |
| S223 | Anthropic: Bloom: automated behavioral evaluations | https://www.anthropic.com/research/bloom | 記事 | 5.2 |
| S224 | Anthropic: Building strong safety evaluations | https://www.anthropic.com/research/building-strong-safety-evaluations | 記事 | 2.3, 5.1, 5.2 |
| S225 | Anthropic: Introducing advanced tool use for Claude | https://www.anthropic.com/research/advanced-tool-use | 記事 | 1.4 |
| S226 | Anthropic: Clio: Privacy-preserving insights into AI use | https://www.anthropic.com/research/clio | 記事 | 3.3 |
| S227 | Anthropic: Patterns and problems in multiagent systems | https://www.anthropic.com/research/multiagent-systems | 記事 | 1.1, 4.1 |
| S228 | Anthropic: Next-generation Constitutional Classifiers | https://www.anthropic.com/research/next-generation-constitutional-classifiers | 記事 | 7.1 |
| S229 | Anthropic: Containing AI agents with honeytokens | https://www.anthropic.com/research/honeytokens | 記事 | 7.2 |
| S230 | Anthropic: Redesigning source control at Anthropic | https://www.anthropic.com/research/redesigning-source-control | 記事 | 8.1 |
| S340 | Claude API: OpenTelemetry span reference | https://platform.claude.com/docs/en/api/opentelemetry/spans.md | Claude API | 3.1, 3.3 |
| S341 | Claude API: Configure thinking | https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration.md | Claude API | 3.1 |
| S342 | Claude API: Use Agent Skills with the API | https://platform.claude.com/docs/en/build-with-claude/skills-guide.md | Claude API | 4.2 |
| S343 | Claude API: Thinking context and caching | https://platform.claude.com/docs/en/build-with-claude/thinking/reference/context-and-caching.md | Claude API | 4.2 |
| S344 | Claude API: Define tools | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md | Claude API | 4.2 |

## スキルごとの資料

試験ガイド（S01）は、すべてのスキルの根拠なので省く。公式資料に記述がないスキルは「ガイドだけ」と書く（いまは、1つもない）。
資料は、読む候補。まとめ資料を書く役は、索引（`index/skills.md`、`index/<番号>.md`）で要る節を選んで読む。

| スキル | 資料 |
|---|---|
| 1.1 Multi-Agent Orchestration | S73, S95, S99, S115, S121, S131, S147, S200, S201, S215, S227, S93, S101, S120, S132, S167 |
| 1.2 Durable Execution and State Management | S49, S92, S93, S112, S113, S114, S116, S175, S201, S216, S217, S218, S34, S35, S36, S73, S79, S96, S98, S103, S105, S107, S111, S121, S137, S167 |
| 1.3 Architecture Selection at Scale | S31, S32, S90, S110, S200, S201, S217, S218, S21, S45, S47, S51, S64, S65, S79, S91, S95, S111, S116, S132, S162, S205 |
| 1.4 Context and Memory Architecture | S45, S46, S47, S48, S49, S50, S79, S51, S53, S54, S55, S96, S111, S193, S202, S219, S225, S32, S60 |
| 2.1 Reliability Engineering for Claude Services | S10, S11, S12, S14, S15, S16, S17, S18, S19, S24, S25, S26, S29, S38, S39, S40, S41, S45, S46, S48, S76, S88 |
| 2.2 Scale and Throughput Management | S10, S12, S13, S18, S21, S22, S23, S32, S44, S51, S56, S83, S116 |
| 2.3 Production MCP and Change Management | S25, S32, S34, S35, S36, S37, S38, S39, S40, S41, S79, S64, S65, S91, S92, S100, S103, S107, S157, S158, S159, S176, S180, S184, S185, S186, S187, S188, S189, S190, S191, S192, S194, S203, S208, S209, S221, S224, S10, S57, S63, S73 |
| 2.4 Retrieval and Knowledge Grounding at Scale | S45, S66, S67, S68, S69, S70, S71, S73, S200, S201, S202, S204, S205, S51 |
| 3.1 Telemetry and Instrumentation | S42, S52, S68, S80, S81, S82, S87, S94, S117, S160, S10, S24, S36, S45, S47, S51, S69, S92, S95, S118, S201, S340, S341 |
| 3.2 Production Monitoring and Alerting | S42, S43, S105, S160, S205, S208, S209, S10, S12, S14, S15, S16, S24, S32, S34, S36, S56, S57, S58, S63, S72, S83, S111 |
| 3.3 Trace Analysis at Scale | S80, S117, S160, S205, S226, S21, S81, S201, S206, S208, S209, S224, S340 |
| 4.1 Complex Failure Diagnosis | S10, S14, S15, S18, S20, S63, S69, S111, S201, S208, S209, S227, S51, S52, S60, S68, S186, S202, S203, S205 |
| 4.2 Incident Response and Learning Loops | S205, S208, S209, S221, S10, S11, S24, S36, S51, S53, S60, S64, S65, S91, S92, S93, S96, S107, S142, S342, S343, S344 |
| 5.1 Evaluation System Design | S72, S166, S205, S206, S207, S222, S224, S204 |
| 5.2 LLM-as-Judge Engineering | S72, S97, S166, S205, S223, S224, S32, S36, S57, S73 |
| 5.3 Online Quality Measurement | S70, S72, S205, S206, S224, S225 |
| 6.1 Cost Architecture at Scale | S21, S30, S31, S32, S33, S42, S43, S44, S51, S52, S56, S57, S61, S62, S98, S118, S156, S174, S12, S83, S111, S115, S200, S225, S228 |
| 6.2 Latency Engineering | S24, S32, S51, S57, S58, S59, S60, S25, S52, S55, S115, S116, S160, S201, S209, S218, S225, S360 |
| 7.1 Runtime Guardrail Systems | S15, S20, S74, S75, S76, S99, S104, S119, S120, S121, S122, S167, S168, S170, S171, S172, S210, S211, S212, S228, S70, S103, S160, S200 |
| 7.2 Threat Defense and Adversarial Testing for Agentic Systems | S65, S74, S96, S103, S104, S122, S153, S173, S181, S182, S183, S186, S210, S213, S214, S229, S211 |
| 7.3 Identity, Secrets, and Audit at Scale | S83, S84, S85, S86, S89, S100, S105, S106, S119, S122, S160, S169, S180, S181, S191, S192, S99, S103, S104, S117, S182, S183, S210 |
| 8.1 Parallel Agent Orchestration for Engineering Work | S130, S131, S132, S133, S146, S161, S220, S221, S230, S147, S160, S172, S205, S227 |
| 8.2 Verification and AI Code Review Operations | S140, S141, S142, S143, S144, S145, S146, S215, S76, S119, S147, S169, S209, S210, S217, S221, S224, S230 |
| 8.3 Unattended and Event-Driven Agent Operations | S97, S98, S101, S102, S134, S135, S136, S137, S138, S139, S170, S172, S216 |
| 8.4 Organization-Wide Coding Agent Configuration | S65, S150, S151, S152, S153, S154, S155, S156, S157, S158, S160, S161, S162, S163, S164, S165, S166, S169, S167 |

### ガイドだけの言葉

スキルには資料があるが、説明の言葉の一部は、取得した資料に記述がないか、薄い（2026-12-26 に `chunks/` を検索した）。まとめ資料では、これらの点を `(guide only)` とする。

| 言葉 | スキル | 資料にあること |
|---|---|---|
| circuit breaker | 2.1 | 応用の側で作る回路の記述はない。Inference hooks が、壊れた検査サーバーへの問い合わせを自動で止める仕組みとしてだけ出る（S75、S76） |
| graceful degradation | 2.1 | 記述がない |
| backpressure、load shedding | 2.2 | 記述がない（待ち行列の一般論もない。急な増加の上限は S12） |
| prompt versioning、段階的な公開（progressive rollout） | 2.3 | プロンプトの版の付け方は記述がない。段階の例は、shadow（S32、S76）、少人数への先行公開（S208）、Skills の版と戻し方（S65）、エージェントの版（S91） |
| 検索の失敗を段階ごとに見分ける（by stage）、confidence signals | 2.4 | 段階ごとの切り分けの手順はない。各段階の役目は S204、S66 |
| SLI、SLO、エラーバジェット | 3.2 | 記述がない |
| head／tail sampling、failure cohort | 3.3 | 記述がない。`traceparent` の sampled flag だけがある（S80、S81） |
| 障害対応の役割と連絡（triage、communication） | 4.2 | 手順はない。例は、振り返りの記事（S208、S209） |
| position bias、judge drift | 5.2 | 言葉としての記述がない。人との一致の確かめ方は S205、S223、S224 |
| 費用の予測（forecasting）、cascade | 6.1 | 手順はない。モデルの使い分けは S32 |
| memory poisoning | 7.2 | S210 に "Persistent memory poisoning" の段落がある（薄い）。書き込める記憶に信用できない入力を入れない、は S96、S103 |

## 読み方の例外

書くのは、読み方を変えたいリファレンスだけ（`通読` か `分割`）。

| 番号 | 読み方 | 理由 |
|---|---|---|

## 並行のときに足した資料（D5・D6）

| 番号 | 資料 | URL | 種類 | 主なスキル |
|---|---|---|---|---|
| S360 | Claude API: Per-message effort | https://platform.claude.com/docs/en/build-with-claude/effort-per-message.md | Claude API | 6.2 |
