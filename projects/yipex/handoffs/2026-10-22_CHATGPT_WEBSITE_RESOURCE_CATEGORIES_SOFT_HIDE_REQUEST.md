# YiPex 官网资源中心栏目软下线 — GitHub Agent 执行交接（请求态）

- 日期：2026-10-22
- 状态：**TASK_CREATED / IMPLEMENTATION_NOT_VERIFIED / NOT_DEPLOYED**（这是工作请求，不是完工报告）
- 官网任务：[yipex-website Issue #6](https://github.com/xuejh9-png/yipex-website/issues/6)
- 本轮明确用户要求：暂时隐藏“洞察文章（blog）/业务案例（case-studies）”两个空栏目，保留本地/源码模板和原始定义，未来通过单一开关恢复；当前只展示“实用指南（guides）/常见问题（faq）”；同步维护站点地图与中英路由。
- 执行仓库：`xuejh9-png/yipex-website`
- 任务建立前官网 main SHA：`120fc1ab800dce7055c0fb4ee787635b93027a22`
- 任务建立前 Context Hub main SHA：`4ba670d21399f1dd4b0d71e95d47f0f6705317e5`
- 以上 SHA 仅是交接创建时的**观测基线**；实现者必须重新读取最新 HEAD，以实际工作树为准。
- 权威约束：`projects/yipex/DECISIONS.md` 的 D-014（当前非文章级整站变更需先预览并经负责人批准再正式部署）、D-061/D-063/D-065（交接、版本追溯、GitHub-first），`SYNC_PROTOCOL.md` 及官网 `AGENTS.md`。D-071 已批准文章自动发布**不适用于**资源中心栏目下线。
- 代码审计提示（创建 Issue 前只读审阅）：`src/content/resources.mjs` 定义原始 `categories`；`src/pages.mjs` 将其映射为资源分类路由及资源页导航；`src/components/ui.mjs` 在顶栏与页脚读取 `categories`；`scripts/build.mjs` 根据 `pages` 生成 `sitemap.xml`、页面清单并每次清理旧 `dist`。`scripts/verify-v73.mjs` 曾含 52 页硬编码断言；应依最新源码改正确预期并新增回归测试，不得删掉其它保护。
- 预期有效果：两类只从公开导航/路由/Sitemap 下线，源代码与模板保留；双语资源中心保留 guides 与 faq 且其他业务页面、现有批准文章、留资系统无变更。
- SEO 限制：不能只通过 CSS 隐藏；下线路由不应作为 200 索引页或 sitemap 条目保留；如果 S3/APISIX 对缺失文件返回 403 而本地为 404，应记录线上基础设施差异，不在此任务擅自调整网关/正式部署。
- 执行者需按 [Issue #6](https://github.com/xuejh9-png/yipex-website/issues/6) 给出真实构建、双语/移动端与恢复开关的验收证据，发布 PR 或按既有提交授权进行源码交付；结束时在同一 `handoffs/` 目录**新建追加式完成记录**，包含完整源码 SHA、测试、回滚及 `NOT_DEPLOYED`。
- 当前未执行本机测试、无 Preview 验证、无源码修改、无线上发布；**严禁把 TASK_CREATED 当作代码已完成**。
