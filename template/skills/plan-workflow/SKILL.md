---
name: plan-workflow
description: "Generic planning workflow for any repository. Use for task breakdown, file change planning, workload estimation, milestone generation, dependency analysis, and risk assessment before implementation."
---

# Plan Workflow

用于任务与执行规划层，目标是回答“怎么做、改哪里、先后顺序是什么”。

## Use When

- 用户要拆任务
- 用户要评估影响范围和文件改动范围
- 用户要工作量估算、风险识别或里程碑
- 用户准备实施，但还没确认最终改动方案

## Core Tags

优先使用这些标签之一：

- `plan_breakdown_tasks`
- `plan_generate_file_change_plan`
- `plan_estimate_workload`
- `plan_generate_milestones`
- `plan_risk_assessment`
- `plan_dependency_graph`

## Mandatory Rule

只要后续可能进入实施，就先创建：

- `ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/03_plan.md`

写完计划后，先向用户汇总并等待确认，再进入代码修改。

计划不能只存在于对话中；必须落盘。计划写完后，本轮回复必须给出计划文件路径、计划摘要和明确的确认请求。

## Output Goals

输出尽量覆盖：

1. 目标
2. 范围 / 非范围
3. 文件变更计划
4. 实施步骤
5. 风险点
6. 验证计划
7. 待确认项

## 03_plan.md Minimum Content

计划文档必须足够详细，让另一个开发者或 AI 可以接手执行：

1. `需求背景`：任务来源、用户目标、当前痛点。
2. `目标`：本次完成后的可验证结果。
3. `范围 / 非范围`：明确做什么、不做什么、延后什么。
4. `现状理解`：已读取的关键文件、当前实现摘要、可复用点。
5. `接口/API Diff 或模块变更说明`：对象、输入、输出、数据结构、配置、权限、兼容性。
6. `文件变更计划`：用表格列出新增/修改/删除/不改但需确认的路径或路径模式、变更内容、原因、风险。
7. `实施步骤`：按可执行顺序拆分，不要只写大方向。
8. `验证计划`：构建、单测、集成、手动、回归、无法验证部分。
9. `风险点与回退点`：技术风险、兼容性、数据、安全、性能、并发、回退方式。
10. `待确认项`：用户必须确认或项目上下文缺失的信息。
11. `交付物清单`：预计生成或更新的 `04_test_cases.md`、`05_api_or_usage_doc.md`、`traceability_matrix.md`、可选审查/质量/安全/发布/回滚/ADR/迁移文件。

若某项不适用，写明原因；不要省略章节。
