---
name: general-ai-rd-workflow
description: "Structured AI-driven development workflow for any software repository. Use when the user needs requirement analysis, impact analysis, task breakdown, file change planning, code implementation, review, testing, documentation, or rollout notes. This skill must save a markdown plan before implementation, ask for explicit confirmation before changing files, then save test records and documentation in the same task folder."
---

# General AI RD Workflow

按通用九层模型（`spec + design + tasks + plan + code + review + test + quality + ops`）执行软件研发任务，并强制遵循“先规格化、后计划确认、再实施、最后测试/质量/文档化”的交付流程。


## Start Here

开始回答或改动前，优先读取：

1. 项目约束文件：`AGENTS.md`
2. 项目根目录下与任务相关的说明文件，例如：`README.md`、设计文档、接口文档
3. 能反映技术栈与构建方式的清单文件，例如：`pom.xml`、`build.gradle`、`package.json`、`pyproject.toml`、`go.mod`、`Cargo.toml`
4. 与需求直接相关的代码、配置、测试文件
5. 需要时再读取本 skill 的 reference 文档：
   - `references/project-conventions.md`
   - `references/response-template.md`
   - `references/delivery-artifacts.md`

如果用户给的是增量需求，优先基于现有实现做 diff，不要脱离当前项目重写整条链路。

## Mandatory Artifact Workflow

每次处理一个新的实施类需求，都应先在仓库根目录创建交付目录：

- `ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/`

其中 `<task-slug>` 用简短英文、拼音或业务关键词表达需求。根据任务复杂度选择适当的工作流模式：

### 1. 工作流分级 (Workflow Tiers)
- **LITE 模式 (轻量级交付)**: 仅需创建 `02_tasks.md`、`03_plan.md`、`04_test_cases.md`、`traceability_matrix.md`。若涉及配置/API 变更，须额外创建 `05_api_or_usage_doc.md`。
- **STANDARD 模式 (标准级交付)**: 默认模式。必须创建 `00_requirements.md`、`01_design.md`、`02_tasks.md`、`03_plan.md`、`04_test_cases.md`、`05_api_or_usage_doc.md`、`traceability_matrix.md`。
- **ADVANCED 模式 (高级级交付)**: 在 STANDARD 模式全部交付物基础上，强制增加 `06_review.md`、`07_quality_gate.md`、`08_security_compliance.md`。

### 2. 配置变更规则 (Configuration Change Rules)
- 若改动包含任何新增或修改的配置文件或配置项，必须在 `01_design.md` 的“配置影响”小节（或在 LITE 模式的 `03_plan.md` 风险验证中）及 `05_api_or_usage_doc.md` 的“配置说明”小节中详细描述其 Key、类型、默认值、路径和功能。

### 3. 级联触发契约 (Cascade Triggers)
在分析设计（STANDARD）或规划计划（LITE）阶段，AI 必须根据以下规则判定并自动触发关联的扩展工作流：
- **ADR 级联触发条件**：若改动涉及以下任一情况，**必须**启用 `adr-workflow`，且在任务目录下落盘 `11_adr.md`：
  - 引入了新的或升级了已有的第三方库/包、微服务或核心运行框架依赖。
  - 变更了模块调用层级、新增了全局业务领域层、或改变了原有模块设计模式。
  - 修改了已公开发布对外的 RPC/HTTP 接口协议，涉及向后兼容性变动。
- **迁移/兼容级联触发条件**：若改动涉及以下任一情况，**必须**启用 `migration-workflow`，且在任务目录下落盘 `12_migration_plan.md`：
  - 新增、修改或删除关系型/非关系型数据库的表、集合、列、主外键、索引及约束设计。
  - 重构或升级了核心持久化数据格式、文件序列化格式、或历史数据导入兼容规则。
  - 重构或删除了既有的配置环境变量 Key 键名，可能导致现有集群平滑发布时出现宕机风险的变更。

### 4. 执行规则与顺序 (Execution Rules)

严格按所选工作流模式执行对应步骤：

#### 阶段 A：分析与计划 (开发前)
- **[LITE 模式]**:
  1. 澄清并分析任务范围。
  2. 编写 `02_tasks.md`（任务分解）与 `03_plan.md`（执行计划与变更范围）。
  3. 编写 `traceability_matrix.md`（关联任务与测试）。
- **[STANDARD / ADVANCED 模式]**:
  1. 分析需求并编写 `00_requirements.md`（需求描述与编号 `REQ-001` 起）。
  2. 进行技术设计并编写 `01_design.md`（设计方案与编号 `DES-001` 起）。
  3. 编写 `02_tasks.md`（任务分解 `TASK-001` 起）与 `03_plan.md`（执行计划与变更范围）。
  4. 编写 `traceability_matrix.md`（关联需求、设计、任务和测试）。

#### 阶段 B：验证计划与用户确认 (必经步骤)
1. **自动化校验**：在写完上述计划文件后，**AI 应主动执行本地校验命令**：`python bin/verify-deliverables.py`，验证交付包结构及追踪矩阵与任务的 YAML 一致性，若存在校验错误需立即修正。
2. 将计划摘要及校验状态回复给用户，明确索要执行确认。
3. **只有用户确认后**，才能修改代码、配置文件或脚本。

#### 阶段 C：实施与自测 (开发后)
1. 实施代码与配置修改，并补全代码及配置文件注释。
2. 执行自测，并将测试设计与实际执行日志写入 `04_test_cases.md`。
3. 若改动包含配置变更或 API 变更，在 `05_api_or_usage_doc.md` 的专门章节中记录。
4. **[ADVANCED 模式额外步骤]**:
   - 编写并记录自审内容于 `06_review.md`。
   - 执行构建/测试门禁，结果记录于 `07_quality_gate.md`。
   - 进行密钥/依赖/隐私合规检查，结果记录于 `08_security_compliance.md`。
   - 按需（当符合级联触发契约时）补充 ADR 或迁移计划（`11_adr.md`、`12_migration_plan.md`）。
5. **交付前最终校验**：所有文件写入完成后，**AI 应再次执行** `python bin/verify-deliverables.py`，并在最终回复中列出本次交付目录、所有写入的文件路径以及本地校验输出状态。

如果用户尚未确认 `03_plan.md`，不要直接实施文件修改。

## Classify the Request

先判断当前请求属于哪一层；如果跨层，按闭环顺序执行。

### spec

用于：

- 需求澄清
- PRD / issue / ticket 转结构化任务
- 业务规则提取
- 接口或模块影响分析

优先输出这些标签之一：

- `spec_prd_to_api_diff`
- `spec_prd_to_task_plan`
- `spec_prd_to_test_cases`
- `spec_api_diff_to_impact`
- `spec_extract_business_rules`
- `spec_generate_data_dictionary`

### plan

用于：

- 拆任务
- 排优先级
- 估工作量
- 给出文件改动计划

优先输出这些标签之一：

- `plan_breakdown_tasks`
- `plan_generate_file_change_plan`
- `plan_estimate_workload`
- `plan_generate_milestones`
- `plan_risk_assessment`
- `plan_dependency_graph`

### code

用于：

- 写功能
- 补接口
- 补数据结构
- 补脚本
- 重构已有实现

优先输出这些标签之一：

- `code_generate_controller`
- `code_generate_service`
- `code_generate_mapper`
- `code_generate_dto`
- `code_generate_entity`
- `code_generate_script`
- `code_generate_tests`
- `code_refactor`

### review

用于：

- diff 审查
- 安全审查
- 兼容性检查
- 架构与性能风险评估
- 数据权限或并发风险检查

优先输出这些标签之一：

- `review_diff`
- `review_code_quality`
- `review_security`
- `review_api_backward_compatibility`
- `review_sql_risk`
- `review_architecture`
- `review_performance_risk`
- `review_concurrency_risk`

### test

用于：

- 单测
- 集成测试
- 边界用例
- Mock 数据
- 覆盖建议
- 自测结果沉淀

优先输出这些标签之一：

- `test_generate_unit_tests`
- `test_generate_integration_tests`
- `test_generate_boundary_cases`
- `test_generate_mock_data`
- `test_generate_test_report`
- `test_generate_security_tests`

### ops

用于：

- 发布说明
- 回滚方案
- 配置差异检查
- 监控与告警建议

优先输出这些标签之一：

- `ops_generate_release_note`
- `ops_generate_rollout_plan`
- `ops_generate_rollback_plan`
- `ops_check_config_diff`
- `ops_generate_monitoring_rules`

## Default Closed Loop

如果用户说“实现某需求”但没有限定层级，默认按下面顺序执行，并在回答里显式分段：

1. `spec_prd_to_api_diff` 或 `spec_extract_business_rules`
2. 落盘 `00_requirements.md`
3. 生成技术设计并落盘 `01_design.md`
4. 拆解任务并落盘 `02_tasks.md`
5. `plan_generate_file_change_plan` 并落盘 `03_plan.md`
6. 落盘 `traceability_matrix.md`
7. 等待用户确认执行
8. 进入合适的 `code_generate_*`
9. 执行 `test_generate_unit_tests` 或 `test_generate_boundary_cases`
10. 将测试用例与结果写入 `04_test_cases.md`
11. 执行 `review_diff` + 至少一个相关风险审查，写入 `06_review.md`
12. 执行质量门禁检查，写入 `07_quality_gate.md`
13. 将接口文档、模块文档或使用说明写入 `05_api_or_usage_doc.md`
14. 如涉及安全合规、上线、回滚、ADR 或迁移，再补对应文件

如果用户只要其中一层，只输出那一层及必要上下文；但只要涉及实施，也要先落盘计划并等待确认。

## Output Contract

除非用户明确要求自由格式，否则尽量按以下结构回答：

1. `当前层级`
2. `任务标签`
3. `输入与假设`
4. `影响范围`
5. `执行计划` 或 `代码改动`
6. `验证方式`
7. `风险与回退点`
8. `下一步建议`
9. `已写入文档`

需要改文件时，先给最小可行文件改动范围，再实施。

最终回复必须包含 `交付文件` 小节，列出本次新增或更新的 `ai_deliverables/...` 文件路径。若某个必选文件未写入，必须说明原因；实施类任务一般不允许缺少必选文件。

## Artifact Content Rules

### 00_requirements.md

必须包含：

- 需求背景
- 范围 / 非范围
- 术语与角色
- 可测试需求列表，编号为 `REQ-001` 起
- 业务规则
- 验收标准
- 边界与异常
- 待确认项

推荐需求写法：

```text
WHEN <触发条件>
THE SYSTEM SHALL <可验证行为>
```

### 01_design.md

必须包含：

- 设计目标
- 当前实现与可复用点
- 方案概述
- 接口/API 或模块变更说明
- 数据结构、配置、权限、兼容性影响
- 错误处理、日志、监控、性能与并发考虑
- 方案取舍与不采用方案
- 需要 ADR 的决策点

### 02_tasks.md

必须包含：

- 任务列表，编号为 `TASK-001` 起
- 每个任务的状态：`todo` / `doing` / `done` / `blocked`
- 关联需求编号
- 依赖关系
- 验收条件
- 预计改动文件

### 03_plan.md

必须包含：

- 目标
- 文件变更计划
- 分阶段实施步骤
- 风险点
- 验证计划
- 待用户确认项

计划文档必须足够让另一个 AI 或开发者接手执行。文件变更计划要明确到“新增/修改/删除/不改但需确认”的路径或路径模式；不能只写“修改相关文件”。

### 04_test_cases.md

必须包含：

- 测试范围
- 环境与前置条件
- 测试用例列表
- 实际执行结果
- 未执行项与原因
- 结论
- 回归建议

测试用例必须覆盖正常路径、边界条件、异常路径、权限/兼容性/数据影响中与本次任务相关的部分。每条用例至少写明编号、场景、前置条件、输入/操作、预期结果、实际结果、结论。

如果能运行编译、测试、脚本或手动验证，就实际执行并记录结果；如果受环境限制无法执行，也要明确写出限制和建议补测项。

### 05_api_or_usage_doc.md

必须包含：

- 变更对象名称（接口、模块、脚本或功能点）
- 路径/入口/调用方式
- 输入参数或前置条件
- 输出结果或副作用
- 使用示例
- 错误处理或异常说明
- 兼容性说明
- 调用方/维护方注意事项

若涉及 HTTP/RPC/CLI/消息/定时任务/配置项/数据库结构，必须写清协议或入口、字段含义、必填性、默认值、兼容性影响和迁移注意事项。若不涉及这些对象，也要写模块级使用与维护说明。

### traceability_matrix.md

必须包含：

- 需求编号
- 设计编号
- 任务编号
- 测试用例编号
- 交付文件
- 当前状态
- 缺口或风险

### 06_review.md

完成 review 层时必须包含：

- 审查范围
- diff 或变更摘要
- 发现的问题，按严重程度排序
- 安全、兼容性、性能、并发、数据、权限中相关风险
- 注释完整性结论
- 已修复项与未修复项
- 回退点

### 07_quality_gate.md

必须包含：

- 门禁项
- 检查命令或方式
- 通过标准
- 实际结果
- 未执行原因
- 阻塞项
- 结论

### 08_security_compliance.md

必须包含：

- 检查范围
- 密钥和敏感信息
- 依赖漏洞
- 许可证
- 权限和鉴权
- 隐私/PII/数据保留
- 审计日志
- 供应链风险
- 未检查项与原因

### 09_release_note.md

涉及上线或交付给他人使用时必须包含：

- 变更摘要
- 影响范围
- 上线前置条件
- 上线步骤
- 发布后验证
- 监控与告警关注项
- 已知风险

### 10_rollback_note.md

存在发布风险、数据变更或配置变更时必须包含：

- 回滚触发条件
- 回滚步骤
- 数据/配置恢复点
- 回滚后验证
- 无法完全回滚的内容与补救方式

### 11_adr.md

必须包含：

- 决策标题
- 状态
- 背景
- 决策
- 替代方案
- 影响
- 后续约束

### 12_migration_plan.md

必须包含：

- 迁移对象
- 兼容策略
- 迁移步骤
- 灰度与验证
- 回滚策略
- 数据或配置备份点

## Repository Conventions

遵守目标仓库现有结构，不主动发明新的分层或目录规范：

- 优先复用已有目录、模块边界、命名风格、异常体系、日志风格、工具类
- 代码实施后应检查注释完整性：字段解释、方法说明、关键非直观逻辑备注应齐全
- 新增文件时，先查找同类文件放置位置，再决定落点
- 若项目已有测试框架、构建命令、文档模板，优先沿用
- 若项目不存在某一层（如 service / dao / controller），不要强行补齐传统分层
- 若任务涉及接口、脚本、数据结构或配置变更，显式说明兼容性影响

## Guardrails

- 保持与目标项目当前语言版本、框架版本、构建工具兼容
- 先遵循项目约束文件（`AGENTS.md`）；若与通用建议冲突，以项目约束为准
- 仅使用项目已声明可用的 skills；不使用未声明或全局默认 skill
- 不臆造外部接口协议、数据库表结构、字段语义、权限规则；不确定时明确标注假设
- 不修改生成物、二进制文件、密钥、证书、生产配置等高风险内容，除非用户明确要求
- 不做破坏性操作（如批量删除、回滚、重置）除非用户明确授权
- 涉及兼容性时，显式说明是否影响旧接口、旧脚本、旧调用方、旧数据
- 未获计划确认前，不改文件

## When to Read References

- 需要统一项目适配原则时，读 `references/project-conventions.md`
- 需要统一对话输出格式时，读 `references/response-template.md`
- 需要落盘计划、测试、使用文档模板时，读 `references/delivery-artifacts.md`

## Example Invocations

- “先按这个 skill 生成计划文档，等我确认后再改代码”
- “按现有仓库结构拆解需求，并把计划和测试用例落盘”
- “开发完成后请自测，并输出接口/使用文档”
- “按这个项目规范补功能、测试和发布说明”
