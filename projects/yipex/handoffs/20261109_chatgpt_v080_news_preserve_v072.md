# YiPex 工作台 v0.8 立项与 0.7.2 回退点保留 — 2026-11-09

- **任务来源**：负责人在当前对话要求保留 0.7.2，后续改版命名 0.8；内容工作台从自动写稿转向新闻情报筛选。当前任务要求优先于历史文件。
- **本次权限范围**：仅 GitHub 代码锚点与新任务定义；未做本机 Mac 工作树/运行时/数据库变更。
- **Context 基线**：本次读取 `SYNC_PROTOCOL.md`（blob SHA `a7d0028f33992708465805dd896b8b2804c16c7e`）及 2026-11-06/08 会议复盘，未进行本地 git pull；Context 完整 revision 未固定，**不得声称本机同步已验证**。
- **v0.7.2 保留**：源码仓库 `xuejh9-png/yipex-growth`，新建 `archive/v0.7.2-20261109` 指向原 `feat/editorial-v072` 当前提交 `b898dd5094505ef1a77209a0891f1cc531e715b8`。远端回读确认指针相等，原 `VERSION=0.7.2`。此分支作为精确代码快照，不继续施工。
- **v0.8 开发**：新建 `feat/v0.8-news-intelligence`，起点同上；加入 `docs/20261109_V080_NEWS_INTELLIGENCE_SCOPE.md`，文档提交 `3679ef8f52cf5cbb01ec91d9020afc38705297ca`，远端已回读；追踪 Issue [#25](https://github.com/xuejh9-png/yipex-growth/issues/25)。
- **主要策略**：约20条高价值去重情报（不足不凑）→ 人工筛约10条 → AI 对话深研/写作。暂停工作台自动文章生成，不删旧任务和已批准内容。
- **当前状态**：`SPEC_COMMITTED / NOT_IMPLEMENTED / NOT_DEPLOYED`；开发分支 `VERSION` 仍为 `0.7.2`，待真实代码实现/测试/UAT与负责人批准后才改 `0.8.0`。当前默认 `main` 仍标记 `0.7.1`。
- **验证**：GitHub 读取两分支 SHA、规范文件和当前 VERSION；**未运行**单测、真实模型调用、Mac App、实际新闻批次或数据保全测试；缺陷不冒充修复。
- **回退**：本轮尚无业务逻辑变更。未来 v0.8 需回到旧源码，可由本机工程 Agent 核对未提交改动后以 `archive/v0.7.2-20261109` 为基础另开工作树或分支，记录 SHA，再构建/回归。不要强推或覆盖用户数据。
