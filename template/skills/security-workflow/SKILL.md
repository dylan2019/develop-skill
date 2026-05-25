---
name: security-workflow
description: "Generic security and compliance workflow for any repository. Use for secret scanning, dependency vulnerability review, license checks, permission boundaries, privacy/PII, audit logging, and supply-chain risks."
---

# Security Workflow

用于安全与合规层，目标是识别变更中的安全、隐私、许可证和供应链风险。

## Use When

- 用户要求安全审查、权限审查或合规检查
- 变更涉及鉴权、权限、密钥、配置、依赖、日志、隐私数据或外部服务
- 发布前需要形成安全与合规记录

## Core Tags

优先使用这些标签之一：

- `security_secret_scan`
- `security_dependency_vulnerability`
- `security_license_check`
- `security_permission_review`
- `security_privacy_pii_review`
- `security_audit_log_review`
- `security_supply_chain_review`
- `security_generate_report`

## Detailed Contract (STANDARD vs LITE Mode)

### A. STANDARD / ADVANCED 模式 (标准/高级级)
安全审计输出必须完整覆盖以下项，并写入 `08_security_compliance.md`：
1. `检查范围`：文件、模块、配置、依赖、接口、数据流。
2. `密钥与敏感信息`：是否引入硬编码密钥、证书、令牌（Tokens）、或生产配置文件。
3. `依赖漏洞`：新增或升级三方依赖的 CVE 风险。
4. `许可证`：新增依赖的开源许可证合规性（如 GPL 限制）。
5. `权限与鉴权`：调用方、角色、边界、横向/纵向越权风险。
6. `隐私与数据`：PII 敏感个人数据、数据脱敏、日志中是否包含明文敏感字。
7. `审计日志`：关键操作与敏感数据变更是否记录操作日志。
8. `供应链风险`：第三方安装脚本、外网依赖包、构建二进制的校验。
9. `未检查项`与原因。

### B. LITE 模式 (轻量级)
如果启用简版安全检查，可在 `04_test_cases.md` 的验证记录中顺带体现，或简述于回答中：
1. 聚焦 **敏感信息扫描** 与 **越权风险评估**，确认无严重隐患。
2. 若使用了依赖引入，确认依赖项安全，无需产出完整文档。

### C. 自动化扫描与密钥防阻断契约 (Secret Scanning Rules)
- **硬编码密钥阻断**：AI 在审查包含 `.env`, `properties`, `yaml` 等配置文件或常量的变更时，**必须强制拦截任何明文密码、API Token、签名密钥**。这些值应被环境变量占位符或配置中心占位符（如 `${ENV_KEY_SECRET}`）代替。
- **验证辅助命令**：在支持的宿主系统上，可自动运行以下工具命令并读取分析其结果：
  * **GitLeaks**: `gitleaks detect --source=. --verbose` (全局扫描) 或 `gitleaks protect --staged` (检查待提交区)
  * **TruffleHog**: `trufflehog git file://. --depth=1`

如果任务已有 `ai_deliverables` 交付目录，且启用了该文件的落盘，必须写入同目录 `08_security_compliance.md`。

## Guardrails

- 不臆造扫描工具结果；未运行工具时明确标注人工自审（Manual Review）或未执行。
- 绝不在最终交付文档中暴露真实的密钥、证书原文或生产环境 Token（若测试需要，使用 Fake 数据占位）。
- 不建议绕过组织内的任何鉴权限制或安全审计策略。
