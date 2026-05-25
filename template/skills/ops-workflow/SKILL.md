---
name: ops-workflow
description: "Generic operations workflow for any repository. Use for release notes, rollout planning, rollback planning, configuration diff checks, monitoring suggestions, and change-management oriented delivery notes."
---

# Ops Workflow

用于发布与运维层，目标是降低上线风险并让变更可回滚、可观察、可交接。

## Use When

- 用户要发布说明或上线步骤
- 用户要回滚方案
- 用户要配置差异检查
- 用户要监控、告警、变更交接建议

## Core Tags

优先使用这些标签之一：

- `ops_generate_release_note`
- `ops_generate_rollout_plan`
- `ops_generate_rollback_plan`
- `ops_check_config_diff`
- `ops_generate_monitoring_rules`

## Output Goals

输出尽量覆盖：

1. 变更摘要
2. 上线步骤
3. 风险点
4. 回滚点与回滚步骤
5. 配置关注项
6. 监控与告警建议
7. 发布后验证建议

## Detailed Ops Contract (STANDARD vs LITE Mode)

### A. STANDARD / ADVANCED 模式 (标准/高级级)
发布运维产出应让接手人知道怎么上线、怎么观察、怎么回退，发布说明写入 `09_release_note.md`，回滚说明写入 `10_rollback_note.md`：
1. `变更摘要`：功能、接口、脚本、配置、数据或依赖变化。
2. `影响范围`：调用方、用户、任务、环境、数据、权限、监控。
3. `上线前置条件`：代码合并、构建产物、配置、数据备份、依赖服务、审批。
4. `上线步骤`：按执行顺序列出，可验证、可暂停。
5. `发布后验证`：接口/页面/任务/日志/指标/数据一致性检查。
6. `监控与告警`：关键指标、错误日志、业务指标、阈值建议。
7. `回滚方案`：触发条件、回滚步骤、数据/配置恢复点、回滚后验证。
8. `交接事项`：调用方通知、文档链接、已知风险、值班关注点。

### B. LITE 模式 (轻量级)
如果任务是轻量级的（如简单的 bug 修复上线），发布记录可简化：
1. 合并在最终的回复中，只需列出极简的 `上线步骤`、`验证方式` 和 `回滚步骤`。
2. 如果修改了配置文件，必须说明该配置如何生效（如重启或热加载），且配置已登记在使用文档中。

### C. 配置差异审计规则 (Configuration Auditing)
- 在检查配置变更时，AI 应主动检查配置项的语法合规性（如 `.properties` 不能有非法空格，`.env` 的 Key 命名需要符合大写蛇形命名 `UPPER_SNAKE_CASE`）。
- 建议的校验方式：
  * 在修改了环境变量模板时，推荐使用 `dotenv-linter` 来检查 `.env` 文件的格式一致性与拼写规范。

## Guardrails

- 不臆造生产环境信息，如无确实信息，标注“依据假设的云/宿主环境进行说明”。
- 不默认存在某个特定闭源部署平台或流水线，尽可能以通用的命令行或容器化方式定义步骤。
- 涉及配置修改、数据迁移、灰度发布、回滚时，必须在上线步骤中显式将“数据备份”和“配置注入”列为第一前置步骤。
