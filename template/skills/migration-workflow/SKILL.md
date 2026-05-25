---
name: migration-workflow
description: "Migration and compatibility workflow. Use for data migration, API migration, config migration, version upgrades, rollout compatibility, and rollback planning."
---

# Migration Workflow

用于迁移与兼容层，目标是让数据、接口、配置和版本变化可灰度、可验证、可回滚。

## Use When

- 变更涉及数据库、缓存、消息、文件、索引或历史数据
- 变更涉及接口版本、字段兼容、配置项或环境变量
- 变更涉及框架、运行时、依赖或部署方式升级
- 用户要求迁移方案、灰度方案或回滚方案

## Core Tags

优先使用这些标签之一：

- `migration_data_plan`
- `migration_api_compatibility`
- `migration_config_plan`
- `migration_version_upgrade`
- `migration_gray_rollout`
- `migration_rollback_plan`
- `migration_generate_report`

## Detailed Contract

迁移产出必须覆盖：

1. `迁移对象`：数据、接口、配置、依赖、运行时或部署资源。
2. `当前状态`：现有结构、旧调用方、历史数据、旧配置。
3. `目标状态`：新结构、新协议、新配置或新版本。
4. `兼容策略`：双写、双读、默认值、版本协商、灰度开关、降级。
5. `迁移步骤`：可暂停、可验证、可回滚。
6. `验证方式`：数据一致性、接口兼容、任务回放、日志指标。
7. `回滚策略`：触发条件、步骤、数据/配置恢复点。
8. `风险与人工操作`：不可自动化部分和责任边界。

如果任务已有 `ai_deliverables` 交付目录，必须写入同目录 `12_migration_plan.md`，并视情况同步更新 `10_rollback_note.md`。

## Guardrails

- 不假设生产数据结构或环境权限；不确定时标注待确认。
- 不建议不可回滚的数据操作，除非明确说明风险并获得用户确认。
- 涉及破坏性迁移时，必须先要求备份与验证策略。
