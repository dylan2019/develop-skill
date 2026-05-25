---
name: adr-workflow
description: "Architecture Decision Record workflow. Use for documenting important technical decisions, alternatives, consequences, and follow-up constraints."
---

# ADR Workflow

用于架构决策记录层，目标是让重要技术取舍可追溯、可复盘、可继承。

## Use When

- 变更涉及架构方向、核心依赖、协议、数据模型、部署方式或长期维护成本
- 用户要求记录为什么选择某个方案
- review 中发现需要沉淀架构约束

## Core Tags

优先使用这些标签之一：

- `adr_record_decision`
- `adr_compare_alternatives`
- `adr_update_status`
- `adr_supersede_decision`
- `adr_generate_constraints`

## Detailed Contract

ADR 必须覆盖：

1. `标题`：简短描述决策。
2. `状态`：Proposed / Accepted / Deprecated / Superseded。
3. `背景`：为什么需要决策。
4. `决策`：选择了什么。
5. `替代方案`：至少说明主要备选方案、优缺点、不采用原因。
6. `影响`：对代码、接口、数据、运维、测试、团队协作的影响。
7. `后续约束`：未来开发必须遵守或避免的事项。

如果任务已有 `ai_deliverables` 交付目录，必须写入同目录 `11_adr.md`；如果项目已有 ADR 目录，也可以同步建议复制到项目 ADR 目录。

## Guardrails

- ADR 记录决策，不替代完整设计文档。
- 不为微小实现细节创建 ADR，除非它会长期影响架构或协作。
- 不把未确认的方案写成 Accepted。
