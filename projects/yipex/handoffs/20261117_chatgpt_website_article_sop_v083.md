# 2026-11-17 · YiPex 官网文章 SOP V0.83 修订与私有 GitHub 同步

**任务**：负责人明确要求“正文写完自审之后直接上传 GitHub，不要每次提醒；选图必须至少确定一个封面，不能复用已用图，必须联网搜贴题素材”。

**状态**：`GITHUB_DOCS_VERIFIED / WORKFLOW_CODE_NOT_CHANGED / IMAGE_BACKFILL_PENDING / PRODUCTION_NOT_DEPLOYED`

## 1. 依据及范围
- 基线：用户上传的官网文章 SOP V0.82 全文；私有 Context Hub 的 `AGENTS.md` / `DECISIONS.md` / `SYNC_PROTOCOL.md`；现有文章自审与选图真实 handoff。
- 开工时通过 GitHub API 实际确认的 Context Hub HEAD：`55d1a7fea02905198bf723c82e673607438f1160`。执行中另有文章 Agent 并发更新同一仓库，首次 `DECISIONS.md` update 遇到 HTTP 409；重新 fetch 最新文件 SHA 后正常提交，**没有**覆盖或重置其他人的改动。
- 对应网站仓库：`xuejh9-png/yipex-website`（只读索引、AGENTS 与素材来源）；增长仓库：`xuejh9-png/yipex-growth`（只读索引和 AGENTS）。
- 本轮未修改这两个代码仓库；仅私有 Context Hub Markdown 规则/索引变更。

## 2. 实际提交

| 文件 | 提交 SHA | 说明 |
|---|---|---|
| `projects/yipex/YIPEX_WEBSITE_ARTICLE_PRODUCTION_SOP_V0.83_20261117.md` | `9e0d9e6efb316d446200458cb51217953da078ad` | 完整新版 SOP（不是增量几行），自审自动私有 GitHub、强制独立新封面及二进制/许可/去重 Gate |
| `projects/yipex/articles/COVER_IMAGE_USAGE_REGISTER.md` | `2740356643b379a82755331c38fd239250802b37` | 轻量台账与历史不完整警示；已知两例历史选定素材标为预留而非上线 |
| `projects/yipex/DECISIONS.md` | `0b1d2e2701db04cc608c28bd4fae23c7ad406258` | D-082 批准持续私有草稿推送授权及封面硬 Gate，明确边界 |
| `projects/yipex/CURRENT_STATUS.md` | `ca6e8a2ea2dc491d398b309265a176032d91add9` | 标注当前 SOP 和尚未测试 |
| `projects/yipex/articles/README.md` | `daf5c4de5474dd400d2a3d35bc35ef3abf31ff5d` | 为文章工作区添加 V0.83/封面台账入口 |

## 3. 已执行验证
- 使用 GitHub 连接器 `fetch_file` **逐个回读**上述 5 文件，确认存在，正文与关键标记可读；最新版文件 blob SHA 分别为 `bed144cf47e42eee07a6cf2064b9db4af2618f9f`、`1062ceac819fd5dc78a4a322f0d4b349e57671da`、`e75fa218d445842fb69a4d9288b2f6c9c9055501`、`db768fba1ccad5a3fa69f7495e20b123f08a431e`、`6a7ab7b2e51d6b35015da43f4516238cfa302a9e`。
- 文章总索引使用的是“当前执行 SOP ... V0.83”，不是英文串 `SOP V0.83`；人工回读首段确认入口与去重规则真实存在。并发文章任务仍在更新总索引，不得用旧快照写回。

## 4. 未完成 / 风险
- **NOT RUN**：工作台 Mac App 程序端自动 GitHub 提交、连接器无人触发、站点构建、Browser/Mobile QA、任何文章实际下载/写入图片、图片 SHA/pHash 全站去重。
- **INCOMPLETE_BASELINE**：历史官网和文章的全部已用图没有在本轮逐张回填入新台账；每篇仍需检查实际站点源码/过去 manifest/可访问社媒。
- **NOT_DEPLOYED**：没有改官网代码或生产云资源。新版授权只覆盖私有 GitHub 自审稿普通入库，不意味着自动公开文章。
- **负责人无需重复确认**：下次完成一篇中文自审稿后直接按 V0.83 提交；正式内容审批/发布权限仍按现行规则。遇权限或事实阻塞须报告真实状态。

## 5. 接手、验证与回滚
- 内容 Agent 下次运行：读 V0.83 → 生成自审正文 → 写 `articles/<slug>` → GitHub 回读 → 二审等后续；视觉阶段按台账和站点已用图联网检索，必须选定和落地全新封面。
- 最小试运行验收：连续 3 篇自审后自动 GitHub 归档；每篇都获得明确可用、不同源且图片实际落地的封面；真实检查 Rights/Dedup，不能用文档条款证明程序已通过。
- 如需撤销本次规范：只对本次五项更新按独立普通 `git revert` 或后续修订决策处理，避免一键撤掉并发 Agent 的其它文章提交；**不强推，不重写 Git 历史**。没有生产部署，因此无线上回滚动作。
