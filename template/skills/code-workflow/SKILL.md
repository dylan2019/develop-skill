---
name: code-workflow
description: "Generic coding workflow for any repository. Use for implementing approved changes, refactoring, generating code artifacts, updating scripts, and delivering code aligned with the repository's current conventions."
---

# Code Workflow

用于代码实施层，目标是在已明确需求和计划的前提下，进行最小可行改动并完成交付。

## Use When

- 用户已确认计划，希望开始改代码
- 用户要求补充某个模块、接口、脚本或数据结构
- 用户要求在现有实现上重构或修复问题

## Preconditions

实施前尽量满足：

1. 已识别目标仓库技术栈与目录结构
2. 已明确改动文件范围
3. 已获得用户对计划的确认
4. 已存在或已创建 `ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/03_plan.md`
5. 已有 `00_requirements.md`、`01_design.md`、`02_tasks.md` 和 `traceability_matrix.md`，或已说明不适用原因

## Core Tags

优先使用这些标签之一：

- `code_generate_controller`
- `code_generate_service`
- `code_generate_mapper`
- `code_generate_dto`
- `code_generate_entity`
- `code_generate_script`
- `code_generate_tests`
- `code_refactor`

## Implementation Rules

- 优先复用已有实现风格与公共组件
- 做最小必要改动，不发明多余层次
- 开发必须补充必要备注，至少覆盖以下内容：
  - 新增或修改的方法：说明用途、关键入参约束、返回语义或副作用（按项目既有注释规范，如 docstring/Javadoc/TSDoc）
  - 新增或修改的关键字段：说明业务含义、取值范围/单位、空值语义或默认值
  - 非直观逻辑（边界条件、兼容分支、性能或安全关键路径）：用简洁注释解释“为什么这样做”
- 注释应简洁且可维护，避免重复代码字面含义的噪音注释
- 改完后至少做一次最小可行验证
- 将结果沉淀到测试文档和使用文档

## Delivery Updates

代码实施完成后必须更新同一交付目录：

1. `04_test_cases.md`
   - 测试范围。
   - 环境与前置条件。
   - 正常、边界、异常、权限/兼容/回归中与本次改动相关的用例。
   - 实际执行命令或手动操作。
   - 执行结果、日志摘要、未执行原因和补测建议。
2. `05_api_or_usage_doc.md`
   - 变更对象、路径/入口、调用方式。
   - 输入参数或前置条件。
   - 输出结果或副作用。
   - 使用示例。
   - 异常处理、兼容性和维护注意事项。
   - 不涉及 API 时，写模块、脚本、配置或功能说明。
   - **配置变更强校验**：如果本次代码改动涉及新增或修改了配置文件或配置属性（如环境变量、属性键值），**必须在此文件的“配置说明”节中详尽记录配置的键名、数据类型、默认值、路径和具体含义**。
3. `06_review.md`
   - 若本次做了自审或风险检查，记录审查范围、问题、风险、已修复项、未修复项和回退点。
4. `07_quality_gate.md`
   - 记录构建、测试、静态检查、覆盖率或兼容性门禁的执行情况；未执行时说明原因。
5. `traceability_matrix.md`
   - 更新需求、设计、任务、测试与交付文件状态。

最终回复必须列出实际修改的代码/配置/文档文件，以及更新的 `ai_deliverables` 文件路径。

## Guardrails

- 用户未确认计划前，不改文件
- 不进行破坏性操作，除非用户明确授权
- 不擅自引入与项目不兼容的新框架或新模式
