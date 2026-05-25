# Skills

## Role Of This File

- `AGENTS.md` 是跨工具共享的公共规则主文件。
- 如果目标工具支持自己的原生入口文件，应由原生入口文件引用、导入或复述本文件中的公共约束，而不是各自维护一套独立大规则。
- 当前模板推荐与以下文件配合使用：
  - `CLAUDE.md`：Claude / Claude Code 兼容入口
  - `GEMINI.md`：Antigravity / Gemini 风格工具兼容入口
- 本文件允许按目标项目补充项目规则，但不得删除或弱化 `Available skills`、`How to use skills`、`ai_deliverables Delivery Contract` 这些模板核心契约。

## Available skills

- general-ai-rd-workflow: 通用 AI 问答式研发工作流技能。适用于任意软件仓库内的多阶段研发任务，覆盖需求规格、技术设计、任务拆解、文件改动规划、代码实现、自审、测试设计、质量门禁、接口/模块文档和上线说明。该 skill 采用九层模型（spec / design / tasks / plan / code / review / test / quality / ops），要求先落盘规格与计划、等待确认、再实施，并在同一交付目录中沉淀测试记录、质量门禁与文档。
- spec-workflow: 通用规格分析 skill。适用于需求澄清、PRD/issue 转任务、接口或模块影响分析、业务规则提取等场景。
- plan-workflow: 通用任务规划 skill。适用于任务拆解、优先级排序、文件变更计划、里程碑与风险评估。
- code-workflow: 通用代码实施 skill。适用于在已确认计划后进行功能实现、重构、脚本补充和代码级交付。
- review-workflow: 通用审查 skill。适用于 diff 审查、安全检查、兼容性评估、架构与性能风险分析。
- test-workflow: 通用测试 skill。适用于测试用例设计、边界场景整理、测试报告与补测建议。
- ops-workflow: 通用发布运维 skill。适用于发布说明、回滚方案、配置差异检查与监控告警建议。
- quality-gate-workflow: 通用质量门禁 skill。适用于定义和检查构建、测试、覆盖率、静态检查、兼容性和发布前准入条件。
- security-workflow: 通用安全与合规 skill。适用于密钥、依赖漏洞、许可证、权限、隐私数据、审计日志和供应链风险检查。
- adr-workflow: 架构决策记录 skill。适用于记录重要技术决策、替代方案、影响范围和后续约束。
- migration-workflow: 迁移与兼容 skill。适用于数据迁移、接口迁移、配置迁移、版本升级、灰度和回滚设计。

## How to use skills

- If the target repository already has `AGENTS.md`, merge the content instead of overwriting it.
- If this file is being initialized for a real project, preserve the template core sections and add project-specific content under `Project-Specific Rules`; do not replace the whole file with a short project summary.
- Before selecting any skill, first read the target repository constraints: `AGENTS.md`.
- If this is the first time the template is copied into an existing project, first familiarize yourself with the project structure and help optimize `AGENTS.md` for that project before normal task execution.
- For tools with native rule entry files, align those entry files with this `AGENTS.md` after project familiarization instead of maintaining conflicting copies.
- Only use skills declared in this file's `Available skills`; do not invoke undeclared/global skills in project execution.
- If the user asks for a cross-layer or end-to-end delivery task, prefer `general-ai-rd-workflow`.
- If the user asks for a single-layer task only, use the matching dedicated skill:
  - requirement / impact / rule analysis -> `spec-workflow`
  - task breakdown / file planning / estimation -> `plan-workflow`
  - implementation / refactor / code generation -> `code-workflow`
  - review / risk check -> `review-workflow`
  - testing / test cases / validation report -> `test-workflow`
  - release / rollback / config / monitoring -> `ops-workflow`
  - quality gate / CI / coverage / static checks -> `quality-gate-workflow`
  - security / compliance / privacy / dependency risk -> `security-workflow`
  - architecture decision / technical choice -> `adr-workflow`
  - data/API/config/version migration -> `migration-workflow`
- Start by reading the selected `SKILL.md`, then load only the needed repository files.
- Always align with the target repository's existing structure, naming, stack, and coding style; do not assume a fixed language or framework.
- If the task involves implementation or file changes, first create a plan artifact under `ai_deliverables/`, select the appropriate workflow tier (LITE / STANDARD / ADVANCED) based on task complexity, summarize the plan, and wait for explicit user confirmation before changing files.
- After implementation, record self-test results, documentation, and configuration changes in the same delivery folder.

## ai_deliverables Delivery Contract

`ai_deliverables/` 是跨平台协作的强制交付区，所有会产生代码、配置、脚本、接口、文档或测试改动的任务，都必须创建一个独立任务目录：

```text
ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/
```

### 1. 分级交付工作流 (Tiered Workflows)

根据任务复杂度和风险，选择以下三种级别之一进行交付：

#### A. LITE 模式 (轻量级交付)
适用于低风险、影响范围小的常规改动（如 Bug 修复、简单代码补丁、单独文档/脚本更新）。
- **必须包含的交付物**：
  - `02_tasks.md`：任务拆解与状态追踪。
  - `03_plan.md`：执行计划与文件变更范围。
  - `04_test_cases.md`：测试设计与实际执行记录。
  - `traceability_matrix.md`：需求/任务与测试追踪矩阵（简化版）。
- **特殊规则**：若在 LITE 模式开发中**新增或修改了任何配置或 API 接口**，必须额外补齐 `05_api_or_usage_doc.md` 对应的配置或接口节，绝不能遗漏。

#### B. STANDARD 模式 (标准级交付 - 默认)
适用于常规功能迭代、模块开发或重构任务。
- **必须包含的交付物**：
  - `00_requirements.md`：可测试需求、业务规则、范围、验收口径。
  - `01_design.md`：技术设计、接口/模块/数据/配置/权限影响、方案取舍。
  - `02_tasks.md`、`03_plan.md`、`04_test_cases.md`、`05_api_or_usage_doc.md`、`traceability_matrix.md`。

#### C. ADVANCED 模式 (高级级交付)
适用于高风险、核心架构调整、涉及重要安全/合规、或大规模迁移的复杂变更。
- **必须包含的交付物**：
  - 在 STANDARD 模式全部交付物基础上，强制增加以下项：
    - `06_review.md`：自审、diff 审查、安全/兼容性/性能/并发风险。
    - `07_quality_gate.md`：构建、测试、覆盖率、静态检查、发布准入结果。
    - `08_security_compliance.md`：密钥、依赖、许可证、权限、隐私和审计检查。
  - 按需补充：`11_adr.md`（架构决策记录）、`12_migration_plan.md`（迁移与灰度计划）。

### 2. 配置变更文档化契约 (Configuration Change Rules)

- **强 visibility 契约**：如果代码改动涉及新增或修改配置文件（如 `.env`、`application.properties`、`config.yaml` 等）或配置属性（如系统常量、动态配置项），**必须**满足以下两点：
  1. 在 `01_design.md` 的“配置影响”中详细记录该配置的设计思路、生效策略（如重启生效、热加载）。
  2. 在 `05_api_or_usage_doc.md` 中开辟独立的**“配置说明”**列表，详尽罗列配置键名（Key）、数据类型、默认值、路径和具体业务含义。

### 3. 交付文件完整性与确认流程

交付文件必须内容完整，不能只写“见上文”“无”“待补充”作为主体内容。确实不适用的章节也要写明“不适用原因”。无法执行的验证必须写明环境限制、风险和建议补测方式。

每次最终回复必须列出本次写入或更新的交付文件路径，并说明：

- 所选用的工作流模式（LITE / STANDARD / ADVANCED）。
- 计划是否已确认。
- 代码/配置/文档是否已修改。
- 是否涉及配置新增或修改，若涉及，说明是否已在 `05_api_or_usage_doc.md` 中记录。
- 测试是否已执行；未执行时说明原因。
- 质量门禁是否通过；安全与合规检查是否适用。
- 后续仍需用户确认或人工处理的事项。

## Existing Project First-Time Initialization

- Copy the template into the target project, but do not treat file copying as initialization completion.
- First read the existing project structure, README, build files, test commands, release constraints, and protected files or directories.
- Optimize `AGENTS.md` into a project-specific shared rules file before normal feature work, but keep the template core sections intact.
- Put project-specific additions under `Project-Specific Rules` or a clearly named project section. Do not scatter project details into the template core unless they refine an existing rule without changing its intent.
- Then align `CLAUDE.md` and `GEMINI.md` with the project-specific `AGENTS.md`, keeping tool-specific differences minimal.
- Prefer putting shared process rules in `AGENTS.md`; keep tool-native files thin and focused on routing or native entry expectations.

## Project-Specific Rules

首次接入真实项目时，把项目专属内容写在本节或其子章节中，优先补充：

- 技术栈、语言版本、框架版本。
- 目录职责、模块边界、命名规范。
- 构建、测试、格式化、检查、启动命令。
- 发布、回滚、配置、环境和数据迁移约束。
- 禁止 AI 修改的目录、文件、密钥、证书、生成物或生产配置。
- 项目术语、核心业务规则、权限和数据边界。

如果本节规则与模板核心契约冲突，应先向用户说明冲突并请求确认，不要直接删除模板核心契约。
