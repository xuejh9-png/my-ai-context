# Stage 12｜交付官网 Agent 的一次性执行任务书（Cequire 双语洞察文章）

> **角色**：YiPex Website Implementation + Frontend QA Agent。负责读仓库/落地正版图片/实现/测试/记录，不重做编辑和视觉决策。
> **优先级**：当前负责人任务 > 本文章冻结资产及SEO规范 > `yipex-website/AGENTS.md` > 历史会议。
> **当前阶段**：来源与版权已选定，**必须先下载图片并完成Visual QA**；本任务书不是已达成所有Stage11 Gate或自动生产部署授权。

## 一、进入项目必须首先读取
1. GitHub共享上下文：`xuejh9-png/my-ai-context` 的本文章目录 `projects/yipex/articles/2026-11-12-cequire-capital-stablecoin-ai-rwa/`。
2. **绝不可编辑的源稿**：`08_Approved_Article_ZH.md`、`09_Article_EN_V1_LOCALIZED.md`；中英术语表 `10_Bilingual_Terminology_Glossary.md`；双语QA `11_Bilingual_Content_QA.md`。
3. SEO/Meta：`12_SEO_GEO_ZH.md`、`13_SEO_GEO_EN.md`、`14_Stage9_SEO_GEO_QA.md`。
4. 视觉：`15_Stage10_Cover_Visual_Decision.md`、`16_Cover_Source_License_Manifest.md`、`17_Bilingual_Asset_Placement_Map.md`。
5. 网站单一源码仓库：`xuejh9-png/yipex-website`。先读取 `AGENTS.md`、`src/pages.mjs`、`src/content/airwallex-ceo-alta-blockchain-article.mjs`、`src/content/ai-code-trust-stablecoin-payment-moats-article.mjs`、`scripts/build.mjs`、相关样式 `src/styles/v73.css`、`docs/20261112_HANDOFF.md`。
6. 如需按标准同步：`xuejh9-png/my-ai-context/SYNC_PROTOCOL.md`；当前两仓的远端最新 HEAD/工作区未提交改动须由Agent**自行再核实**，不能把本交接编写时SHA当执行时HEAD。

## 二、Primary Objective
新增**同一篇**中英双语正式Insights文章，使用已选中的真实 Unsplash 许可封面，并继承现有网站组件。目标路由（部署前尚不存在）：
- EN: `/resources/blog/cequire-100m-stablecoin-ai-rwa/`
- ZH: `/zh/resources/blog/cequire-100m-stablecoin-ai-rwa/`

只完成本篇文章，不重构站点、付款/报价模块、CRM或其他文章。

## 三、执行顺序（不可跳门）
**A. 资产下载与Visual QA先行**
- 从 Kate Trysh 原作品页面 https://unsplash.com/photos/a-view-of-a-city-from-across-the-water-3Si_buQHhYs 下载无水印高清图片；核对图片本身确为原页所选作品，记录原始SHA256、像素宽高、MIME、体积与授权。
- 按 `16_...`制作 `financial-district-hero.webp` 和 `financial-district-og.jpg`，按 `17_...`配置共享图片及两种alt文字。保持金融区主体完整；WebP、JPG均需本地解码校验，不准用搜索预览缩略图或热链。若下载源不匹配、出现未经核实的第三方商标/人物、裁切严重失败，**立即报告BLOCKED，不能自行换图**。
- 预先测试宽高比例（桌面16:9，OG1200×630，Mobile如有必要单独裁切）；用真实文件进行桌面和手机构图检查；满足后将素材、来源与SHA写进网站源码仓库或既有资产来源清单，并更新共享资产 manifest 的实际证据。
- 如果视觉QA尚未通过，不得创建带虚假本地图URL的发布候选页面或正式部署。

**B. 原稿结构转换，不做内容二次创作**
- 在现有 `src/content/` 增加与现有文章模块一致的新双语 `.mjs`，并在 `src/pages.mjs` 的现有资源映射接入；具体模块名、对象结构以当前HEAD的相邻正式文章为准。
- 中英正文、数字、段落、七个H2、[1]–[11]脚注与17个外部来源网址完整保留；不能把研究日期当公开发表日期。
- 不允许生成新FAQ/FAQPage或补虚构数据；未批准的“YiPex AI代理支付”“RWA投资产品/托管”“与Cequire、Visa、Circle合作”**不得写入官网**。对外使用USDC现有已批准口径；不能从历史Deck拼接新业务承诺。
- 使用已定封面，无第二张正文装饰图。文章页沿用既有长文导语样式/字体（见网站2026-11-12 handoff），不得新增一套视觉设计系统或更改全站 typography。

**C. 双语SEO/GEO精准落地**
- 中英 H1 可见原稿逐字保持；HTML title/meta desc、OG标题描述分别取 `12`/`13`，不机械互译、不乱改 slug。
- 现有站点生成 canonical、hreflang、BlogPosting、sitemap、OG 的能力优先复用；不能注入第二套冲突的Head或新 `llms.txt`。分享图实际可访问且为该篇封面，Schema image不能为空或404。
- 引用来源锚点保持可访问；反向检查Zawya 404，但**不擅删批准正文脚注**，出现外链坏链应独立报告。
- 参考原文关联内容，在已有真实路由上作同语种延伸阅读内链；不能把EN跳到ZH文章，也不能链接禁止公开口径的历史文章。
- CTA 沿用已有“了解跨境收付方案/提交需求”入口；保留来源上下文；不改CRM字段、表单API或配置。

**D. 真实技术与浏览器验收**
- 先核对执行时HEAD、工作区未提交改动、冲突文件；只提交本篇范围。避免覆盖其他Agent。
- 至少运行 `npm run build`、`npm run verify`（如果当前HEAD的脚本或环境不同，记录实际命令及错误）；针对新增文章加专项检查，核实双语页面返回200、H1/7个H2、来源数量、meta/canonical/hreflang/sitemap、OG链接图片成功解码、无多余FAQ。
- **实际浏览器**分别测试ZH/EN桌面1440px及手机360、375、390、414px（必要时768px）：字重、行距、导语左对齐、主图构图与裁切、长标题断行、卡片图片、图片视觉质量、超宽溢出、source链接、CTA/表单。
- 如果与现有站点2026-11-12导语排版更新冲突，遵守现有组件规则，**不要复制旧日期的文章排版**。
- 真实验证CTA→表单→校验；不能生成真实客户提交记录。若无法安全E2E，报告NOT VERIFIED。
- 编译成功不代表业务/视觉/移动端完成；缺浏览器证据不能写PASS。

## 四、禁止行为
- 不创建新站点、不使用AI生图替换已选摄影、不临时改标题/段落/产品事实；不添加没有阅读目的的图片。
- 不重写已批准的中英内容，不修改其他文章；不动S3/CloudFront配置与API/CRM/表单契约。
- 不安装新的工具依赖、不强推、不清理他人的未提交内容、不改/删除历史决策。
- **当前用户安排由另一个Agent实现官网，不意味着本交接授权自动发布到生产；正式发布仍遵守当前部署审批与回滚规则。**

## 五、交付/验收结果（Agent回填）
1. 官网源码新增/修改文件清单，执行前后完整SHA与实际测试SHA；镜像来源及原始/成品图SHA。
2. 真正运行的构建/检查命令和输出，不支持的写NOT_RUN。
3. 10张基本截图：ZH/EN × (1440, 360, 375, 390, 414)；至少证明标题、Hero、导语、正文、CTA无错位或横向溢出。
4. 运行时页面地址（本地/预览）+ 真实图片URL；必要时人工/业务终验。
5. 明确 `READY_FOR_REVIEW` 或 `BLOCKED`、可复现风险与回滚步骤。
6. 只在批准并实际生产部署后填 `DEPLOYED` 和线上实测SHA、时间、URL；否则持续 `NOT_DEPLOYED`。
7. 按 `SYNC_PROTOCOL.md` 追加式写入 `projects/yipex/handoffs/`，不能伪造用户无需验收的闭环。

## 六、建议实施范围（新增/修改示意）
- 网站：`src/content/cequire-capital-stablecoin-ai-rwa-article.mjs`、`src/pages.mjs`、新增受控图片文件、必要的`ASSET_SOURCES.md`/专项QA脚本（确有必要才加）；没有证据不修改样式/模板。
- 上下文：更新`16_Cover_Source_License_Manifest.md`的真实SHA/尺寸，追加工程完成后的独立handoff；切勿将本交接的“计划文件”误认为已在仓库中。
