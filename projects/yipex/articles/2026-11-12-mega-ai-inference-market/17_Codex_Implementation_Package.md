# Codex / WorkBuddy / 工程团队一次性实施交接｜MEGA 双语行业洞察

> **编辑交付状态**：`READY_FOR_ENGINEERING_IMPLEMENTATION / ZH_APPROVED / EN_CONTENT_QA_PASSED / SEO_GEO_PREPARED / COVER_BINARY_STAGED / NOT_DEPLOYED`。
>
> **注意：本文件授权范围是 Engineering Implementation Candidate 和 QA，**不是自动部署或经营事实审批。工程人员在现有 `xuejh9-png/yipex-website` 项目内实施，是否发布正式生产由负责人另行按原有授权流程决定。负责人已表示“我去找工程发布”，本交接不抢跑上线。

## A. 首先读取并冻结的权威输入（按顺序）

Context Hub：`xuejh9-png/my-ai-context` → `projects/yipex/articles/2026-11-12-mega-ai-inference-market/`

1. **已批准中文版**：`06_Article_ZH_V1.1_REVIEW_RESOLVED.md`，blob `b7133fa15c2e42429916c89a0bda58d7f8cf04ca`；用户 2026-11-12 在当前会话明确批准，`08_ZH_Approval_Record.md` 记录审批。
2. **英文版**：`09_Article_EN_V1_LOCALIZED.md`，blob `bc7c6a1e711123d226c0bbbc5b73a7148afdbc2b`；双语内容 QA `10_Bilingual_Content_QA_and_Glossary.md` PASS。
3. **中文 SEO/GEO**：`11_SEO_GEO_ZH.md`（HTML Title、Meta、slug、Canonical、链接）。
4. **英文 SEO/GEO**：`12_SEO_GEO_EN.md`（英文独立语义关键词、Title、Meta）。
5. **视觉冻结**：`14_Visual_Need_and_Routing.md`、`15_Source_Rights_and_Asset_Manifest.md`、`16_Visual_QA_and_Placement_Map.md`。
6. **实际二进制封面**：`assets/shared/server-racks-hero.jpg`，blob `f0c57382cc8d6e5405dab4189f2add4c7ae31523`；`assets/shared/og-1200x630.jpg`，blob `72fc4c15bb962ff592f782a7769e11dc546c4bc5`。
7. **本篇事实研究**：`02_Evidence_Pack.md`，独立二审 `05_DeepSeek_Independent_Review.md`，裁决 `07_Review_Adjudication_V1.1.md`。
8. 工程仓根目录 `AGENTS.md`、现行 `src/pages.mjs`、`scripts/build.mjs`，并遵守 Context Hub `SYNC_PROTOCOL.md`。

**禁止根据旧日期的会议、学习内容或 AI 推断追加 YiPex 产品、监管、商业 Claims。**

## B. 本次 Scope / Do Not

**目标**：在现行网站唯一源仓库完成一篇中英双语洞察文章的候选实现，带实际 Pexels Hero、OG 分享图、来源、双语 SEO 元数据与正常语言路由；对测试缺陷负责并给出真实验收证据。

**必须做**：
- 对照现行源仓库最新分支/HEAD，确保无并发未提交内容被覆盖；本条任务不得新建 `yipex-v7.4` 等副本。
- 在现有资讯文章体系统一注册新 `resources/blog/mega-ai-inference-capacity-market` 路由，中文和英文两页使用同一 semantic slug；保留站点已有 header/footer/related-category/breadcrumbs/sitemap 逻辑。
- 在 `src/content/` 新建本篇内容模块，**逐段保持批准的 ZH/EN 正文**，包括粗体、斜体、三个 H3 风险小节、结语、7 组来源列表及二手白皮书限制；允许结构化为现有 `structure/blocks` 数据形式，不改变事实或语言。
- 配置从 11/12 号 SEO/GEO 包复制的各语言独立 HTML Title、Meta/OG 描述、H1、同语义 URL、自指 canonical、en/zh-CN/x-default hreflang、`BlogPosting` + 现有可见面包屑结构化数据（不能无条件加 FAQPage）。
- **发表时间**必须是实际初次发布日期；2026-11-12 是新闻研究截止，不得被冒充为网站发布日。`dateModified` 使用真实更新日期。
- 复制 Context Hub 中的物理 JPG **到本网站内部资产路径**：
  - `public/assets/mega-ai-inference-capacity-market/server-racks-hero.jpg`
  - `public/assets/mega-ai-inference-capacity-market/og-1200x630.jpg`
  每份复制后校验 Git blob SHA 与 `15_Source_Rights_and_Asset_Manifest.md` 一致，不要 hotlink Pexels，不要复用另一篇文章的路径，也不要用 CSS 摆出假图片。
- Hero 画面无叠字，原站 Editor Hero 模板即可；提供 ZH/EN alt、摄影来源、许可证链接和“非 MEGA 官方设施/非合作”的双语限定。
- 洞察列表卡中出现文章预览，只有相关的相关文章内链可作为延伸阅读，不强加 YiPex 支付产品推销、线索留资 KPI 或本文未批准的商业案例。

**明确禁止**：
- 改写、删减批准正文；给 MEGA 编造合同细则、币价、成交额、官方关系、白皮书一手审计已完成。
- 让 Codex 重新翻译英文或自行改选封面、生成虚构截图、添加无事实支持的业务流程图。
- 新增可见 FAQ 或 `FAQPage` JSON-LD；当前 FAQ 仅为研究候选，不是用户已批准的正文。
- 修改 CRM 表单接口、客户数据、潜在客户评分、全站 CTA 或支付链路；不要自动发布生产。

## C. 工程兼容性硬约束：当前 Insight 模板自动插 CTA

核验 2026-11-12 读取的 `yipex-website/src/pages.mjs`：
- `insightArticlePage(c,a)` 在侧边栏直接调用 `articleLeadCta(c,a,c.t(a.cta.button),'inline')`；
- 在末尾渲染 `<section class="article-cta">… a.cta.heading/body/button …</section>`；
- 该实现默认所有文章都是销售 Lead 文章。

**本篇无获批商业 CTA**，直接按默认模板加入会在 `a.cta` 为空时抛错；硬填通用“获取支付方案”又破坏内容与业务目标。

**要求的最小实现**：为本篇设置明确的 editorial-only/no-sales-CTA 类型参数或存在性检查，在不影响其它文章当前 CTA 的前提下，仅抑制本篇侧栏销售按钮和文末 `article-cta` 区块；保留 Sources、目录、Footer。禁止对其它现有文章批量移除销售 CTA。工程完成后分别断言：(a) MEGA 中英文没有销售 CTA、无 `undefined`/异常；(b) 既有有 CTA 洞察文章仍正常展示原 CTA/追踪参数。

## D. 视觉放置与 QA 要求

- Hero：照片 1800×1013，位置在 H1/摘要/文章 Meta 之后、正文 TOC 前；`object-fit:cover` 复用现行站点组件，重排非缩放。
- OG：1200×630，独立文件；中文/英文各自 Title/Description，图片共享、无叠字。
- 衍生卡图：用 hero，`cardFit:cover`。
- VI：遵守 `#FAFCF8`、`#0D2119`、`#357E22`、Inter/PingFang SC、标准站点字号层级；图片不要调成重度绿滤镜或加大量装饰。
- 语言映射：ZH 与 EN 使用相同摄影、各自 alt、source/credit/Meta，所有站内链接落在对应语言的真实目标。
- 浏览器截图/真实渲染检查：1440 Desktop；768 Tablet 如有；**360/375/390/414px** mobile 中英各测试。H1 换行、长英文词、正文引用锚点、目录、摄影裁切、列表卡、Credit、Footer、横向滚动均要验收。Mobile 重排，不可整页缩放。
- 链接与结构化数据：七条正文编号来源准确落地，可点击；Google/Site audit 检查 canonical、hreflang reciprocal、OG url/image、`BlogPosting`、sitemap 包含两语言 URL，robots 不阻断。
- SEO 不等于搜索收录：没有 GSC/Bing 的实际数据不能说“已经收录/已经 GEO 引用”。

## E. 工程验证命令及门禁

在当前网站仓库（Node 20+）：
```sh
node scripts/build.mjs
node scripts/verify-v73.mjs
node scripts/verify-search.mjs
# 必要时运行：node scripts/audit-v73.mjs
```
以上列为**工程待执行**，本编辑交接方并未运行。请根据脚本帮助实际参数选择真实本地静态服务（不要用带 CRM 定时任务的 serve.mjs 误触发生产业务），不要把模板内历史测试记录当成现在的新测试结果。若本次没有动 Lead 入口，可只读运行 `node scripts/check-intake-health.mjs`，任何蜜罐探测须确认无真实 CRM 记录。

工程必须提供：
1. 实际修改文件及其 commit SHA、`git status` / 当前分支、部署前基线。
2. 构建、静态/浏览器和移动 QA 的真实输出；PASS / FAIL / NOT_RUN 分开列。
3. 中英源 blob SHA 内容追溯、七条来源、Meta/Schema/Canonical、摄影 SHA；以及 CTA 隔离回归。
4. 用户可打开的中英文候选预览链接或真实截图证据；若浏览器无法打开，明确 `BROWSER_QA_NOT_RUN`。
5. 生产环境部署**未经当前任务授权**。交给负责人审核候选实现后按现行发布审批另行操作。
6. 如需回滚，保留普通 Git 反向提交与已部署网站的快照；代码 revert 与生产回滚是两件事，禁止强推。

## F. 本篇重点风险与上线前核查

- MEGA 官方白皮书全文未直接逐段审计；合同交易、模型验证、隐私仍属设想。这些**不得在页内 SEO / FAQ / Schema 被升级为“已经推出”**。
- 使用同一 Pexels #4508751 图片的站内另一篇文章仍存在。已经在素材 manifest 主动披露复用；工程不要悄悄改图。
- 本篇不是 YiPex 稳定币支付案例，因此不应强行加公司服务 CTA。页面的通用导航 / Footer 是否保留按现行网站标准处理。
- 新闻截止时间固定为 2026-11-12；若实际上线明显晚于新闻日期，需要编辑重新核对 12 月计划状态后再改正文，不能在未查证时只把“计划”替换为“已上线”。
- 已有其它 AI 文章将被迭代的可能性不在本次 scope 内，工程只改本篇最低必要代码。
