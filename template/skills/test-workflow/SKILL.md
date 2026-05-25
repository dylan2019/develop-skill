---
name: test-workflow
description: "Generic testing workflow for any repository. Use for generating test cases, boundary scenarios, mock data, test reports, validation plans, and summarizing executed or missing verification work."
---

# Test Workflow

用于测试与质量层，目标是明确如何验证改动是否正确、稳定、可回归。

## Use When

- 用户要你设计测试用例
- 用户要边界场景、异常场景、Mock 数据
- 用户要测试报告或补测建议
- 开发完成后需要沉淀验证结果

## Core Tags

优先使用这些标签之一：

- `test_generate_unit_tests`
- `test_generate_integration_tests`
- `test_generate_boundary_cases`
- `test_generate_mock_data`
- `test_generate_test_report`
- `test_generate_security_tests`

## Output Goals

输出尽量覆盖：

1. 测试范围
2. 环境与前置条件
3. 用例列表
4. 实际执行结果
5. 未执行项与原因
6. 结论与补测建议

## Detailed Test Contract (STANDARD vs LITE Mode)

### A. STANDARD 模式 (标准交付)
测试产出必须区分“测试设计”和“实际执行结果”，写入 `04_test_cases.md`：
1. `测试范围`：本次覆盖的功能、接口、模块、脚本、配置或数据变化。
2. `环境与前置条件`：分支、依赖服务、配置、数据准备、账号权限、Mock 条件。
3. `测试用例`：表格字段包含：编号、类型、场景、前置条件、输入/操作、预期结果、实际结果、结论。
4. `用例类型`：根据任务选择正常、边界、异常、权限、安全、兼容、性能、并发、回归。
5. `实际执行记录`：命令行输出、手动操作结果、日志或输出摘要。
6. `未执行项`与原因、剩余风险。
7. `结论`：是否通过、阻塞项、回归建议。

### B. LITE 模式 (轻量交付)
无需编写庞大表格，仅需在 `04_test_cases.md` 中记录极简自测摘要：
1. `执行的验证命令/操作` (例如：`npm run test`, curl 请求路径)。
2. `关键输出日志摘要` (仅需贴出最终的通过行或关键异常行)。
3. `自测结论` (明确表示是通过或失败)。

如果测试属于某个实施交付包的一部分，必须写入同目录 `04_test_cases.md`，并同步更新 `traceability_matrix.md`。

## Guardrails

- 若无法实际执行测试，必须明确写出限制条件（如环境缺失），并提供手动建议。
- 要区分“理论用例设计”和“已实际执行结果”。
- 涉及关键路径或配置项变更时，优先补充边界与异常场景。
