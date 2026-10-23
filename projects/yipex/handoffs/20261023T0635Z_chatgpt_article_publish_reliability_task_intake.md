# 2026-10-23｜YiPex 工作台文章发布可靠性升级任务登记（ChatGPT）

## 状态与任务入口
- **状态**：`TASK_REGISTERED / NOT_IMPLEMENTED / NOT_TESTED / NOT_DEPLOYED`。这是负责人本轮明确要求将工程任务上传 GitHub 后的登记，不是执行完成或生产发布的证据。
- **执行入口**：[yipex-growth Issue #1 新增范围评论](https://github.com/xuejh9-png/yipex-growth/issues/1#issuecomment-6359074491)；沿用既有 Issue，不重复建任务。
- **完整可执行任务书**：[docs/tasks/20261023_ARTICLE_PUBLISHING_RELIABILITY_UPGRADE.md](https://github.com/xuejh9-png/yipex-growth/blob/main/docs/tasks/20261023_ARTICLE_PUBLISHING_RELIABILITY_UPGRADE.md)。任务书内容已通过 GitHub 回读校验。
- **任务书提交**：`xuejh9-png/yipex-growth@1306fffafde97dc82ea2e70612523226f1212b35`；**仅新增文档，没有实现代码变化**。

## 开工读取的基线（仅为本次登记时快照，实际施工必须刷新）
- **Context revision pinned**：`xuejh9-png/my-ai-context@bd27e658bd4315b2de6f7462c30906e72e260560`，基于已读取的 `SYNC_PROTOCOL.md`、`projects/yipex/AGENTS.md`、决策与当前状态。
- **工作台代码基线（上传任务前）**：`xuejh9-png/yipex-growth@72b7ee9e3a10e8bbf724ad44ab8c8a3b32185972`（正式工作台 0.6.9）；任务书提交后 HEAD 变为上述 `1306fff...`。
- **官网代码基线**：`xuejh9-png/yipex-website@d9876867befee5ebe91fe75eca2c8960749fb023`；生产源码仍以独立部署证据核实，不能用 GitHub HEAD 代替。
- **本地运行状态**：ChatGPT 本轮未访问 Mac、本地未提交 diff、AWS 和 Google Search Console。上述为 GitHub 可读证据，不等于本机工作树或生产验证。

## 执行范围（任务书为唯一细则）
1. 修复第 11 篇新增文章触发的固定数量断言阻塞，**不得破坏现有十篇的回归保护**。
2. 对批准文章增加中英页面、路由、列表静态链接、Sitemap 的**部署前硬门禁与部署后线上核验**。
3. 对文章任务的整站差异部署增加**变更范围检查**，阻止混入未批准的其他官网改动；不擅自缩小必需对象、不扩大 AWS 权限。

## 安全边界
- **本任务不授权生产部署测试文章或更改发布授权范围**。先在隔离环境完成正例/负例/故障注入，不对生产触发 `deploy-s3.sh --yes`。
- 保留现行 D-071（批准文章自动上线）、D-074（官网对外公开内容 USDC 口径）；不改批准正文、CRM/表单、支付、凭据、IAM、DNS 或 CloudFront；共享 S3 不启用 `--prune`。
- 不做 Google 后台抓取验收、IndexNow、`lastmod`、旧 S3 对象清理；这些不纳入本任务，以免扩大范围。
- 开工前检查两个代码仓库远端 HEAD、本地 `git status`/`git diff`、PR/Issue、最新 handoff。不要覆盖并行未提交工作；新任务不得从历史 0.6.9 交付记录推断已经施工。

## 真实验证与交接
- **本轮代码测试**：`NOT_RUN`（只完成任务登记与 GitHub 文档上传）；不存在可声称的新增文章模拟测试。
- **本轮正式生产发布**：`NOT_DEPLOYED`；**本轮线下测试**：`NOT_RUN`。
- **未完成事项**：实际编写修复代码；模拟第 11 篇的正负例与故障注入；回归既有十篇/双语/批准内容/安全边界；验证部署变更集与网站端核验；填写执行者真实源码 SHA 和结果。
- **下一步**：有本地权限的 WorkBuddy / Codex / Claude Code 按上述 Issue 和完整任务书直接接手，完成后依 `SYNC_PROTOCOL.md` 写真实测试、完整 SHA、未完成项及回滚，审查后再决定是否发布产品版本。
- **回滚**：此次仅新增 GitHub 任务文档；如需撤销该文档，按正常审查流程通过 `git revert 1306fffafde97dc82ea2e70612523226f1212b35` 撤回文档提交（不得强推）；Issue 评论为历史登记记录，可另行更新执行状态。无生产变更需要回滚。

本 handoff 用于跨 Agent 接手，不重复复制完整工程任务书，也不改写已批准的长期业务决策。
