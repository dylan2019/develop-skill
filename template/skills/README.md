# Skills Overview

`skills/` 目录同时提供一套总控 workflow 和多个分层 workflow。

这些 skill 的公共选择规则由项目根目录 `AGENTS.md` 统一声明；`CLAUDE.md`、`GEMINI.md` 等工具原生入口应尽量复用 `AGENTS.md`，不要各自复制一套长期分叉规则。

## 推荐选择方式

- 需要完整交付闭环：`general-ai-rd-workflow`
- 只处理需求分析：`spec-workflow`
- 只处理任务规划：`plan-workflow`
- 只处理代码实施：`code-workflow`
- 只处理审查：`review-workflow`
- 只处理测试：`test-workflow`
- 只处理上线运维说明：`ops-workflow`
- 只处理质量门禁：`quality-gate-workflow`
- 只处理安全合规：`security-workflow`
- 只处理架构决策记录：`adr-workflow`
- 只处理迁移兼容：`migration-workflow`

## 执行前校验

- 选 skill 前先读取项目约束文件：`AGENTS.md`
- 项目执行仅使用 `AGENTS.md -> Available skills` 中声明的 skill
- 若通用建议与项目约束冲突，以项目约束为准
- 实施类任务必须遵循 `AGENTS.md` 中的 `ai_deliverables Delivery Contract`

## 组合关系

标准闭环通常为：

```text
spec -> design -> tasks -> plan -> code -> test -> review -> quality -> ops
```

其中：
- `general-ai-rd-workflow` 负责跨层串联与交付物落盘
- 分层 skill 负责在单一环节内做深度处理

## 交付物与分级交付标准

交付物采用分级（LITE / STANDARD / ADVANCED）托管于 `ai_deliverables/<yyyyMMdd_HHmmss>_<task-slug>/` 目录：

### 1. 工作流级别

- **LITE 模式 (轻量级)**：仅需交付 `02_tasks.md`、`03_plan.md`、`04_test_cases.md`、`traceability_matrix.md`。但若代码改动包含**配置或 API 变更**，则必须补充 `05_api_or_usage_doc.md`。
- **STANDARD 模式 (标准级 - 默认)**：必须交付下述的全部 7 个核心文件。
- **ADVANCED 模式 (高级级)**：在 STANDARD 模式基础上，增加 `06_review.md`、`07_quality_gate.md`、`08_security_compliance.md`。可按需选配 `11_adr.md` 或 `12_migration_plan.md`。

### 2. 核心交付物定义

- `00_requirements.md`：可测试需求、业务规则、范围、验收口径。
- `01_design.md`：技术设计、接口/模块/数据/配置/权限影响、方案取舍。
- `02_tasks.md`：任务拆解、状态、依赖和验收条件。
- `03_plan.md`：确认前的详细计划，包含文件变更计划、风险、验证计划和待确认项。
- `04_test_cases.md`：测试设计、实际执行记录、未执行原因、结论和回归建议。
- `05_api_or_usage_doc.md`：接口、模块、脚本、配置或功能使用说明。若代码改动涉及新增/修改配置文件或配置项，必须在此文件的专门章节中详细列出配置键名、类型、默认值、路径和功能说明。
- `traceability_matrix.md`：需求/设计/任务、测试和交付物追踪矩阵。

最终回复必须列出本次工作流写入的所有交付文件路径。

## 复制到新项目后的建议

1. 将当前目录中的 `skills/` 复制到目标项目根目录
2. 确认目标项目根目录已有合并后的 `AGENTS.md`
3. 如果目标工具有原生入口文件，再补 `CLAUDE.md`、`GEMINI.md` 等薄适配文件
4. 优先补充项目目录职责、测试命令和发布约束
5. 最后按项目需要补充分层 skill 的细节规则
