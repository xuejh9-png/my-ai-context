# YiPex 稳定币供应收缩文章｜双语官网草稿PR #19 交接

- 日期：2026-11-12
- 用户本轮指令：“把后续的包括选封面都一起完成，然后上github，封面一定需要图片，不要用官网仓库的图片。”
- 现有业务规则：中文源V1.1已获负责人批准；YiPex公开仅USDC（D-074）；本轮没有要求生产部署。
- 网站仓库：`xuejh9-png/yipex-website`
- 从`main@01258f43b829566383879d2cdf0cdaebd5eb6efd`建立独立分支`feature/stablecoin-supply-liquidity-20261112`。
- **GitHub Draft PR：[ #19](https://github.com/xuejh9-png/yipex-website/pull/19)**；PR创建时HEAD `5605f3c8115637134dc6d912ec56d465c1cce805`，后续变动需以PR最新SHA为准。
- 对应网站任务：[#18](https://github.com/xuejh9-png/yipex-website/issues/18)，本轮已评论同步PR链接和剩余Gate。
- 当前状态：`WEBSITE_CODE_IN_DRAFT_PR / APPROVED_BILINGUAL_CONTENT_EMBEDDED / REAL_EXTERNAL_PHOTO_EMBEDDED / LOCAL_IMAGE_BINARY_NOT_STAGED / RUNTIME_QA_NOT_RUN / NOT_DEPLOYED`。

## 实际执行

1. **外部真实封面**：Tom Fisk / Pexels `3057963`，作品页面 https://www.pexels.com/photo/top-view-photography-of-cargo-ship-with-intermodal-containers-3057963/ ，许可 https://www.pexels.com/license/ 。这张图**不是官网仓库现有图片**。图片实际可由Pexels网页展示，已嵌入[GitHub图片预览](https://github.com/xuejh9-png/yipex-website/blob/feature/stablecoin-supply-liquidity-20261112/docs/editorial/2026-11-12-stablecoin-supply-cover.md)。当前实现用HTTPS图片源直连Hero、资源卡、OG和BlogPosting图像，不伪装为已本地落库。
2. **中文/英文页面内容**：增加`src/content/stablecoin-supply-contraction-business-payments-article.mjs`，从已批准`08_Approved_Article_ZH.md`与`09_Approved_Article_EN.md`转换，保留每语言7个H2、4个来源、完整段落和两条数学假设报价。源MD分别归档在网站`docs/editorial/`。
3. **网站集成**：`src/pages.mjs`注册双语URL、资源卡入口、7章TOC、CTA；支持仅本篇用的标准HTML `ul` 和远程Hero来源。 `src/components/ui.mjs`文章卡图片可直接加载经确认的外部照片。`scripts/build.mjs`使OG/Schema引用外部HTTPS图像，保留其他文章本地资产逻辑。
4. **SEO/GEO**：ZH/EN Title、Meta、BlogPosting/BreadcrumbList、canonical/hreflang使用已有站点结构；本文没有额外FAQPage。中英文路径：`/zh/resources/blog/stablecoin-supply-contraction-business-payments/`、`/resources/blog/stablecoin-supply-contraction-business-payments/`（路径为**源码预期**，未部署验证）。
5. **发布安全**：新文章路由先标`noindex, follow`，以免未经正式发布批准就被索引。网站主分支未修改，未合并PR，未执行生产部署。

## 真实验证

通过已连接GitHub连接器从Context Hub与Draft分支分别回读中文/英文源文及新模块、页面模板、文章卡模板与构建脚本，进行逐项文本完整性和静态约束检查：

- 中文：**58/58**个已批准的正文段落、章节标题或列表文本保留；7/7正文H2；
- 英文：**58/58**个项目保留；7/7正文H2；
- 4条来源及[1]–[4]文内引用均有对应；
- 100,000 USDC演示，4.99/4.96本币净报价 → 499,000/496,000、差额3,000；
- 新内容模块未命中公开禁用资产或品牌名；
- 同一张Pexels #3057963图片URL进入正文Hero、资源卡、OG及Schema构建逻辑，未复用原官网`container-port.jpg`；
- `main...feature`GitHub Compare显示8个相关文件，Draft PR创建时ahead by 8、behind by 0。新建的`docs/editorial/2026-11-12-stablecoin-supply-qa.md`记录核验。

**不可宣称通过的项**：

- 当前执行环境只能通过GitHub API读写私有源码，不能下载Pexels JPEG原始字节；没有本地资源图片的尺寸/SHA、裁切/压缩、手机构图证据。
- `npm run build`、`npm run verify`：`NOT_RUN`（私有仓库没有本地挂载可运行工作树，也没有配置GitHub Actions CI）。
- ZH/EN真实网页1440、360、375、390、414px浏览器QA：`NOT_RUN`。
- 官方网站：`NOT_DEPLOYED`，线上页面路径及最新部署SHA未核验。本轮是GitHub Draft PR，并不等于上线。

## 风险和下一步

1. P0：有本地和外网权限的工程端下载**同一张Tom Fisk/Pexels #3057963**，按网站Hero规范裁切优化，校验品牌/尺寸/照片SHA256，将JPEG或WebP实际上传当前开发分支；切换远程URL为本地相对路径并回归。**不得用官网旧图替换，除非用户新授权。**
2. P0：运行真实Node构建、网站verify以及双语浏览器/移动端视觉QA；保留真实失败ID、截图、测试SHA。之前的静态检查不算这些。
3. 正式上线前：移除预览用noindex，校准发布日期，核对图片授权、最终SEO/OG/Schema、数据和品牌门禁，再由负责人明确发布批准。没有批准不得合并部署。
4. 若失败，保留Draft PR为可审查状态，注明BLOCKED，不虚构成败结果。

## 回滚

Draft PR未合并，可关闭PR与删除隔离分支（保留GitHub历史记录）；如已通过正常合并，再用普通`git revert`撤销相应提交并运行回归。严禁force push和生产环境未经授权回滚。
