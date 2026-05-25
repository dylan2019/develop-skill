---
name: spec-workflow
description: "Generic specification workflow for any repository. Use for requirement clarification, PRD or issue analysis, impact assessment, interface or module diff analysis, business rule extraction, and turning fuzzy requests into structured implementation inputs."
---

# Spec Workflow

用于规格与需求层的分析任务，目标是把模糊输入整理成可执行的结构化输出。

## Use When

- 用户要你澄清需求
- 用户提供 PRD、issue、接口描述，希望你做影响分析
- 用户希望提取业务规则、边界条件、约束与兼容性影响
- 用户暂时不要求直接改代码

## Core Tags

优先使用这些标签之一：

- `spec_prd_to_api_diff`
- `spec_prd_to_task_plan`
- `spec_prd_to_test_cases`
- `spec_api_diff_to_impact`
- `spec_extract_business_rules`
- `spec_generate_data_dictionary`

## Output Goals

输出尽量覆盖：

1. 输入摘要
2. 关键假设
3. 业务规则
4. 影响范围
5. 接口/API 或模块 diff
6. 风险点
7. 后续建议

## Detailed Output Contract

需求分析结果应尽量结构化到可直接进入计划阶段：

1. `输入来源与上下文`：用户原始需求、关联 PRD/issue/接口文档、已读取的代码或文档。
2. `需求拆解`：功能点、业务规则、角色/权限、状态流转、数据约束。
3. `现状对照`：当前已有实现、缺口、冲突点、可复用模块。
4. `影响范围`：接口、页面、服务、任务、脚本、配置、数据库、缓存、消息、权限、测试、文档。
5. `接口/API 或模块 diff`：新增、修改、删除、不兼容点；没有 API 时写模块 diff。
6. `边界与异常`：空值、重复、并发、权限不足、超限、外部依赖失败、历史数据。
7. `验收口径`：可观察结果、测试重点、必须满足和可延后事项。
8. `风险与待确认`：把不确定信息显式列出，不用猜测填满。

如果分析结果会被后续实施使用，应先落盘到 `ai_deliverables/.../00_requirements.md`，再进入设计、任务拆解和 `plan-workflow`，最终由 `03_plan.md` 等待用户确认。

## Guardrails

- 不臆造缺失协议、表结构、字段语义、权限规则
- 不直接进入代码实施，除非用户明确要求且已走计划确认流程
- 不脱离现有仓库实现给出完全重写式建议
