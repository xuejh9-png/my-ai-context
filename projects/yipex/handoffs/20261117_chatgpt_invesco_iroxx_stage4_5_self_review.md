# 2026-11-17 · 景顺 IROXX 上链储备基金文章 Stage 4–5 交接

**状态**：`GITHUB_VERIFIED / ZH_V1_SELF_REVIEWED / USER_APPROVAL_PENDING / INDEPENDENT_REVIEW_PENDING / NOT_DEPLOYED`

## 1. 当前任务与授权边界

负责人本轮明确指令：“下一步，然后直接自己自审然后上github”。

- 已完成 Stage 4 中文 V1 全文、Stage 5 ChatGPT 自审、提交到私有 Context Hub 文章审稿目录。
- 当前只完成 GitHub 内部内容存储，**没有**获得正式中文正文批准；不代表跳过 SOP 独立二审、英文、SEO/GEO、视觉、官网工程或正式发布。
- 本次未写入 yipex-website / yipex-growth 代码仓库，未接触 Mac 工作树、云服务和生产环境。

## 2. 版本与上下文来源

- 开工时 `my-ai-context/main`：`a1fc4114d8cd7d939008f56628f0bfbc95d16932`（GitHub 远端 branches/main 实际回读）。
- 开工时 `yipex-growth/main`：`cce772569bd0ed6a36a2c482ec71f097b2718ea2`（只读，未更改）。
- 依据：`projects/yipex/DECISIONS.md` D-074 USDC-only、`AGENTS.md`、`SYNC_PROTOCOL.md`、YiPex 官网文章 SOP V0.82，以及 SEC IROXX 招募说明书。
- 正文提交：`4220a90b60fd7006f6ee2c523ebf1e64f8f02d8d`。
- 证据包提交：`1ab857ca00d9438f0a9c538bfacd0928a17b906e`。
- 自审记录提交：`666853f5f74ba61b24f53fef1298804a2e5bbf5d`。
- 单篇 README 提交：`bf1efdce2d726fbcaed6527a060ce88efbe9d13d`。
- 文章总索引更新提交：`db860c9213aab7a45b9b8587605b85a78667cf74`。
- 本交接单独追加提交于上述内容之后；未覆盖其它工作记录。

## 3. 文件入口

- [中文自审正文](../articles/2026-11-17-invesco-iroxx-onchain-reserves/01_Article_ZH_V1_SELF_REVIEWED.md)
- [Evidence Pack](../articles/2026-11-17-invesco-iroxx-onchain-reserves/02_Evidence_Pack.md)
- [自审裁决](../articles/2026-11-17-invesco-iroxx-onchain-reserves/03_Self_Review.md)
- [单篇 README](../articles/2026-11-17-invesco-iroxx-onchain-reserves/README.md)
- [总索引](../articles/README.md)

## 4. 本轮真实验证

使用 GitHub 连接器 `fetch_file` 回读上述 **5** 处文件，均返回存在、blob SHA 和正文内容：
- 正文 blob：`18a038130935eabb2e64f930fcf7b988f66dd44f`，6,219 字符 / 4,416 汉字（字符数量是静态检查，不是 Google Docs 字数）。
- 证据 blob：`7b19802ab47247ef25ca0f974098743b4fd7ecba`。
- 自审 blob：`4630e148a53bdf7ddc5999eee1578db6dfb21cff`。
- 单篇入口 blob：`b8ef165f8ced1e37f1e78b35f985bdf5992f055f`。
- 总索引 blob：`9906557b5e75b564bdac81ef3bda91c023f448ac`，存在本选题链接。

运行于 GitHub 返回文章文本的 JS 静态检查：6 个主体章节、选定标题、[1]–[5] 引用标记、SEC URL 均存在；`/USDT|HKD|CNH|CNY/` 无命中。自审核心概念边界通过，并承认发行记录没有独立链上复核。

**注意**：以上是真实 GitHub 文件存在性/文本静态 QA；未调用本机 CLI、CI、网站构建、浏览器 QA、链上节点或独立审稿。正式文案质量与行业事实仍应经独立编辑审阅。

## 5. 未完成事项与风险

- **未验证**：合约与 11/16 的两笔铸造交易哈希、80,008 份精确口径；发行人实用客户数、AUM、赎回表现、成本节省。
- **待确认**：负责人尚未明确批准中文 V1；需要独立审稿/事实复核，再进入批准流程。
- **已知限制**：SEC 基金文件描述的是制度安排，不等于实测链上链下对账、清算到账或安全风险被消除。
- **代码与部署**：本次源码仓库未修改；源码测试 SHA 为 `NOT_APPLICABLE`，部署状态 `NOT_DEPLOYED`，线上 SHA `UNKNOWN`。

## 6. 回滚及下一步

如需撤销，针对新增文档与索引按相反次序执行普通 `git revert`，保留审计与历史；禁止 `push --force`。没有生产部署，无生产回滚动作。

**下一步**：独立审稿与 ChatGPT 裁决；负责人明确批准中文源稿后，再启动双语内容/SEO/视觉/工程发布 Gate。不要把“GitHub 已提交”写成“网站已上线”。
