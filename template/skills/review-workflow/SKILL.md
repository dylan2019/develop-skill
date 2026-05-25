---
name: review-workflow
description: "Generic review workflow for any repository. Use for code review, diff review, security checks, compatibility assessment, architecture review, performance risk analysis, and governance-oriented feedback."
---

# Review Workflow

用于审查与风险治理层，目标是发现实现中的问题、隐患和回退点。

## Use When

- 用户要你 review 一段代码或一批 diff
- 用户要检查安全、权限、兼容性、SQL、架构、性能或并发风险
- 用户希望在合并前获得治理视角的结论

## Core Tags

优先使用这些标签之一：

- `review_diff`
- `review_code_quality`
- `review_security`
- `review_api_backward_compatibility`
- `review_sql_risk`
- `review_architecture`
- `review_performance_risk`
- `review_concurrency_risk`

## Output Goals

输出尽量覆盖：

1. 审查范围
2. 发现的问题
3. 风险等级或优先级
4. 影响说明
5. 修改建议
6. 回退点
7. 注释完整性结论（字段解释与方法说明是否齐全）

## Detailed Review Contract (STANDARD vs LITE Mode)

### A. STANDARD 模式 (标准级)
审查输出要按问题优先，写入 `06_review.md`：
1. `审查范围`：分支、diff、文件列表、功能范围、未覆盖范围。
2. `发现的问题`：按 High / Medium / Low 排序；每条包含文件/模块、问题、影响、建议。
3. `待验证风险`：区分已确认缺陷和需要运行环境验证的风险。
4. `专项检查`：安全、权限、兼容性、SQL/数据、性能、并发、配置、日志、错误处理，按相关性填写。
5. `注释完整性`：新增/修改字段、方法、非直观逻辑是否有注解说明。
6. `回退点`：哪些改动可直接回退，哪些涉及数据或配置恢复。
7. `结论`：是否建议合并/发布、必须修复项。

### B. LITE 模式 (轻量级)
为了避免阻塞轻量级修改流程，审查建议应极为精炼：
1. **限额审查**：仅挑出最多 3 条最严重（Critical/High）的潜在隐患，不列中低优先级的优化项。
2. 若无严重问题，仅需记录：“经 Diff 审查未发现 Critical 风险，注释完整性通过”。

如果本次审查属于某个实施交付包的一部分，且启用了该文件的落盘，应写入同目录 `06_review.md`。

## Guardrails

- 审查结论要尽量基于现有代码与实际 diff
- 风险判断要区分“已确认问题”和“待验证风险”
- 如涉及安全或兼容性，要显式提示影响对象
- code review 必查字段/方法注释完整性（按项目既有注释规范）；若缺失需明确标注问题与建议修复方式
