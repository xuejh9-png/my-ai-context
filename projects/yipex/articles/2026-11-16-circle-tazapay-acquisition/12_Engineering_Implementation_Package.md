# Stage 12｜YiPex Circle × Tazapay 双语文章工程实施任务书

> Status: `EDITORIAL_APPROVED / ZH_EN_CONTENT_GATE_PASS / SEO_PREPARED / HERO_SOURCE_SELECTED / WEBSITE_NOT_IMPLEMENTED / NOT_DEPLOYED`.
> 角色：Senior Frontend Implementation + QA Agent（依现有站点做增量实现），不是内容主笔或事实定义者。
> 执行仓库：`xuejh9-png/yipex-website`。本轮编写任务书时已读取的网站 HEAD：`161112c0f15eefb548484116afa50294e007899b`；执行时先重新拉取并核对 HEAD，不能把这条 SHA 当永久最新。
> 源材料仓库基线：`xuejh9-png/my-ai-context`，目录 `projects/yipex/articles/2026-11-16-circle-tazapay-acquisition/`。
> 负责人批准信号：本聊天 2026-11-16 的「批准继续」，对应批准 V1.2 中文源正文并进入后续双语内容与发布准备；**不授权绕过素材、构建、手机 QA，也不把“稿件批准”冒充发布成功。**

## 1. 本轮目标

在现有 YiPex 官网代码库中，把已获批准的 Circle 拟收购 Tazapay 行业文章做成符合现有站点规范的中英双语正式文章页面。高优先级是内容准确、读者理解、可信度、检索可见性和线索 CTA；避免新增首页或改变销售/CRM 业务系统。

注意：本任务已完成 **双语正文、SEO/GEO 和 Hero 素材来源选择**，但 **Hero 的生产字节与全端视觉 QA 尚未完成**。允许开始实现候选，但当正式素材不满足 Gate 时禁止上线。

## 2. 输入（只认以下具体文件，不用旧版候选）

1. [Approved ZH Article](05_Approved_Article_ZH.md)
2. [Approved EN Article](06_Approved_Article_EN.md)
3. [Bilingual QA & Terminology](07_Bilingual_Content_QA_and_Glossary.md)
4. [ZH SEO/GEO](08_SEO_GEO_ZH.md)
5. [EN SEO/GEO](09_SEO_GEO_EN.md)
6. [Visual Asset & License Manifest](10_Visual_Asset_and_Source_License_Manifest.md)
7. [Material Placement Map](11_Material_Placement_Map.md)
8. 项目级 `AGENTS.md`、`DECISIONS.md` 中 D-074 USDC-only、以及 `SYNC_PROTOCOL.md`。新任务不得覆盖独立二审或原 V1.1。

## 3. Source Audit（实施前必做）

- `git fetch`、`git status`，识别是否存在 Mac 本地其它 Agent 未提交改动、与本次任务重叠的 PR，避免覆盖。
- 查看 `src/pages.mjs` 与 `src/content/resources.mjs`、相近的双语行业洞察文章模块，复用现有 `articleInline`、目录、CTA、来源和品牌样式。
- 当前站点已有 `resourceArticle`、`articleLeadCta` 等实现，类别和路由必须以真实代码为准；不能因本文是新闻分析就擅自创建新框架、类别或平行站点。
- 特别注意现有 `src/pages.mjs` 里已有其它 2026-11 行业文章；新文件命名应避免撞 slug，新增内容实体和路由后要连到 Resource Index。
- 先核实引用 [1]–[8] 的公开链接、日期和交易状态；如出现重大事实变更（收购完成、监管否决、关键数字撤回），停止覆盖已批准正文，报告阻塞并请负责人处理。
- 不能把别的文章中仍有的禁用币种直接复制进本文。D-074 对最终公开页面一体适用。

## 4. Content / SEO Implementation

- 把 `05`、`06` 中正文与来源清单完整保留，不能合并段落造成信息丢失；中文与英文各有 6 个 H2 / 15 个 H3，长期引文 [1]-[8] 应保持准确、可点击。
- 两种语言均呈现标题、简介、正文、来源、作者/时间、可用的目录导航和站点 CTA。
- 中文/英文 HTML Title、description、OG、Article schema、canonical/hreflang 按 `08` / `09` 实施；本稿 **无获批 FAQ 问答**，禁止从正文自由生成 FAQ Schema 或添加未经批准问答。
- Route slug 建议 `circle-tazapay-acquisition-local-payouts`，最终遵循当前站点 Industry Insights 对应的双语路径。检查文章列表索引和站内中英切换。
- 发布日期应等于真实上线日期，不可因内容准备完成就宣称已上线；事实截止 2026-11-16 不等于网站部署日期。
- YiPex 第六章不许扩大为牌照、银行关系、具体付款保证或与 Circle/Tazapay 现有合作。保持源稿限定及仅 USDC 的公开表述。
- CTA 使用现有 `articleLeadCta` 与 `contact`，保留 `source_type`、`source_slug`、`content_slug`、`cta_position` 和 UTM 参数，不能改 `leadEndpoint`、飞书/CRM 字段。

## 5. Visual Asset Implementation

- 只使用已选许可源照片 `hero-port-vancouver-2026`，见 `10`。从 Unsplash 官方照片页下载素材并保留原图链接、摄影师与许可证信息。
- 转成适合现有站点的本地优化图片，桌面 16:9、窄屏 3:2 优先按既有文章组件实现。需要实际浏览器查看清晰度与裁切；禁止 AI 自行改图生成人脸、金融仪表盘或 Circle 合作标签。
- 使用 `11` 指定的同一 shared asset。中英文 alt 分别来源于 `10`。
- 若无法下载来源、无法确定画面里有无受限商标或无法通过真实视觉 QA：`ASSET_BLOCKED`，不得把未验收 placeholder 用于正式发布。

## 6. QA → Fix → Release Gate

在网站源码所对应环境内，至少运行并记录真实输出：

1. `node scripts/build.mjs`
2. `node scripts/verify-v73.mjs`（依当前实际脚本入口与构建依赖）
3. 静态内容检查：逐项核对中英 6 个 H2 / 15 个 H3，关键 4 亿股票对价、250 亿年化业务额、2027 预计交割、CPN 230/413/580 亿年化快照、约 60% 交易量与加拿大服务主体、无 YiPex-Circle/Tazapay 合作暗示。
4. 最终静态构建 D-074 全局扫描，**不得只查源 Markdown**。如已有旧页违反规则，指出精确路径及来源和影响范围；不要未经授权对整个站点盲目重写。
5. 真实浏览器 **ZH/EN × desktop / 360 / 375 / 390 / 414px**：标题层级、正文行距、H2/H3、长英文词、引用链接、Hero 16:9/3:2、移动端不溢出、图片 ALT、资源列表卡、文章内链、CTA、表单。
6. `node scripts/check-intake-health.mjs` 只读健康检查（使用蜜罐，不新增真实 CRM 数据）或按站点最新流程验证 CTA → contact → lead，严格禁止生产线索测试污染。
7. 检查 `datePublished`、OG 图片、canonical/alternate/hreflang、结构化数据的来源和双语页面可抓取性。

**放行标准**：内容准确 + Hero 正式资产和许可证完整 + 本地构建/回归 PASS + ZH/EN 双语真实浏览器和 Mobile QA PASS + CTA/Lead 链路真实验收 + 发布授权范围符合当前决策。任一未完成，不得报 `DEPLOYED`。D-071 只适用于真正完整获批的工作台内容包，不能用来绕过本任务还未过的素材/工程门禁。

## 7. 执行输出与审查

- 汇报修改范围、SHA、源码路径、测试命令和**实际输出**、视觉 QA 截图（若工具支持）、新路由、未解决问题、是否部署（如未部署标记 `NOT_DEPLOYED`）。
- 遵循 `SYNC_PROTOCOL.md`：原仓库正常提交/推送（授权范围内），再写独立追加式 handoff；不得 `reset --hard`、强推、覆盖别人的未提交修改。
- 工程实现不是获客效果：上线后另以索引、文章 CTA 和有效 Lead 反馈判断业务结果。

## 8. Do Not

- 不修改已批准源稿及历史独立二审；不新增产品/合规事实。
- 不替换品牌视觉体系、不重做首页、不安装框架或引入不必要依赖。
- 不把图片直接链接到外部 Unsplash CDN 当正式静态站资产（除非项目已有明确许可和技术标准）；需实际下载优化本地托管。
- 不伪造测试、生产发布、浏览器 QA 或和 Circle/Tazapay 合作的关系。
