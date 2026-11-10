# Stage 12｜YiPex 加拿大稳定币文章工程接力任务

> 负责人 2026-11-10 已明确批准中文 V1.2，当前完成英文本地化、双语内容校验、ZH/EN SEO/GEO 和“不新增图片”的视觉决策。**2026-11-10 更新：已经选定 1 张正式封面摄影；详见 13_Cover_Asset_Manifest.md。** 此文件是准备实现/预览的任务，不代表内容包经负责人完整验收或获本轮正式部署授权。**

## 输入与源码基准

- Context repo：xuejh9-png/my-ai-context，目录 projects/yipex/articles/2026-11-10-canada-stablecoin-safety/。
- 冻结中文：06_Approved_Article_ZH.md。
- 已完成英文：07_Approved_Article_EN.md。
- 双语 Gate/Glossary：08_Bilingual_Content_QA_and_Glossary.md。
- 两语元数据：09_SEO_GEO_ZH.md、10_SEO_GEO_EN.md。
- 视觉决策：11_Visual_Routing_Decision.md；封面资产源/许可/尺寸/裁切：13_Cover_Asset_Manifest.md。
- 官网页源码：xuejh9-png/yipex-website，读取时 latest commit d9876867befee5ebe91fe75eca2c8960749fb023；**此 SHA 只是 ChatGPT 本轮读取基线，不代表本地工作树干净或线上代码版本**。
- 约束：源码根 AGENTS.md、Context Hub 的 projects/yipex/DECISIONS.md（特别是 D-071、D-074）和 SYNC_PROTOCOL.md。

## 目标

实现**只读的中英双语预览候选**。做到“文章在真实站点代码中可构建、可预览、可 QA”；只有在确认内容包最终批准、独立高风险审查要求已满足且具有适用发布授权后，才能进入生产发布。不能因 D-071 就推定当前这份通过对话协作生成的文章已经拥有工作台 job 的审批状态。

## 执行范围

1. 同步网站最新代码，先确认 git status / branch /远端 SHA / 未提交变更 / 其他 Agent 任务。不得重置或覆盖未提交成果。
2. 按已有双语长文模板注册一个文章实体，保持 Approved ZH/EN 原文及全部 [1]–[8] 引用和真实来源链接。不得让 Codex 改写内容、补充法律观点、生成并不存在的 FAQ、假造发布日期。
3. 本篇是监管/资金安全行业洞察，语义类别应为现有 `blog`（Insights），**不得混充业务案例或实用指南**。已核到 `src/content/resources.mjs` 的 `publicCategorySlugs=['guides','faq']`，blog 处于隐藏状态：先在预览/隔离分支实现并检验分类注册、归档列表与双语路由；真正启用公开奖励栏会改变导航/站点地图，须作为本篇上线发布影响范围列明并纳入审批/差异核对。不得在其他分类塞假数据。
4. 对新闻长文采用现有站点的文章模板、稳定路由规则、正常站内来源/CTA 映射。Article/FAQ/Canonical/hreflang 仅按存在的可见内容与真实 route 生成；FAQ 本轮无独立批准问答，不得创建新的 FAQ 或 FAQ Schema。
5. 严格按 SEO 包分别实现中文/英文标题、Meta、自然语言标题、内链和通用联络 CTA；对 Contact 引用原有表单和来源参数，不触碰 leadEndpoint、字段键名、蜜罐/同意逻辑。
6. **本轮有一张封面**：使用 13_Cover_Asset_Manifest.md 锁定的 Matthew Henry / Unsplash 多伦多金融区摄影；本地获取原图、检查许可与第三方权利、裁切为文章 Hero、资源卡、OG 用图并按现有网站资源规范持久化，ZH/EN 共享无文字摄影。正文四层风险保持文本分段，不新建 AI 配图或用户案例资金流图。不靠 placeholder 欺骗图片硬 Gate。
7. 禁止重新引入任何 D-074 禁止的稳定币品牌和代码/元数据词项，扫描最终可公开构建产物；若旧站历史已有污染，应与此次新增范围分开报告，不掩盖。
8. 输出真实预览产物和 QA 证据（不是“已改好”文字报告）。初次仅提交可审查源码/预览分支（依本地授权），**不要自动执行生产 deploy**。

## 最低 QA / 验收

- 按仓库文档实际执行 `node scripts/build.mjs`，记录命令、退出码、build SHA、生成的 ZH / EN URL；无本地访问时明确 NOT_RUN。
- 文本对照：中英七节完整、标题和句段无丢失/乱序、英文非机翻回退、所有日期/数字及草案例外一致；[1]–[8] 均可点开，不能因 Markdown 解析漏掉尾注。
- 元数据：ZH/EN 各自标题、描述、canonical、hreflang，目录 / 文章卡 / sitemap 均同状态；不可让隐藏分类与“已发布”状态矛盾。
- 桌面和移动：ZH/EN × 360 / 375 / 390 / 414px（必要时 768）真实浏览器；重点长 H1、正文 2800+ 英文词、引用链接和滚动 / 断行。
- CTA 跳转 / 表单参数：只做正确且安全的非生产验证；如果触碰表单，另运行 `node scripts/check-intake-health.mjs` 并保存输出，不产生客户线索。
- 禁止把构建 PASS、GitHub commit、预览成功当作正式上线；实际网页公开后需另验真实 URL、页面 hash 与 sitemap，并复核当日法规/条款状态。

## 停止条件与报告

HIGH RISK（加拿大新兴法规 + Circle 条款 + 冻结/丧失权利）：**合规/法律发布审查状态未知，正式对外环节标记 BLOCKED**，不能把中文负责人批准当法律终审。若栏目启用、发布日期、源文发布时间或旧页面结构产生未授权的公共变更，同样停在预览阶段。

交接按 SYNC_PROTOCOL 记录源码 SHA、分支/测试时点/真实结果/失败编号、未完成项、回滚（普通 revert），并生成追加式 handoff。不要自动新建冗余网页副本、第二个 Blog 系统或多个 Agent。
