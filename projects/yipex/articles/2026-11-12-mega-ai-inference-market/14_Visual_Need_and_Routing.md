# Stage 10｜Visual Need & Routing Decision｜MEGA AI 推理市场

> 时间：2026-11-12。状态：`VISUAL_ROUTING_DONE / COVER_ASSET_STAGED / NOT_DEPLOYED`。
> 决策依据：已批准 ZH V1.1、EN V1、双语 QA、ZH/EN SEO/GEO；官网《YiPex VI Brand Guidelines V1.0》工程适配版。

## 1. 视觉是否必要

**需要一张封面图，但不需要额外的正文图。**

- 阅读目的：立即让非专业读者识别 AI 推理基础设施真实存在的硬件场景，提升行业文章可信度；不承担解释可转让合同机制的任务。
- 最小充分视觉：**一张真实数据中心照片**，统一用于中文版、英文版的 Hero / 洞察列表卡，另有 1200×630 版本用于 OG。正文讨论是非已验证的远期合约；制作买卖关系图容易暗示产品已上线，不做。
- 不新增 MEGA 标志、合同交易系统 UI、价格图或资金流；这些会暗示项目已披露实际上未公开的信息。
- 不把图片当作 MEGA 或 YiPex 自有机房、算力供应商或已签约合作项目；需要明确 editorial illustrative image 信用说明。

## 2. 已选定真实照片（可直接使用的二进制文件已入库）

**照片源**：Pexels [Brett Sayles — Server Racks on Data Center #4508751](https://www.pexels.com/photo/server-racks-on-data-center-4508751/)。官方摄影页面注明摄影师 Brett Sayles、免费使用，原图 5568×3712；仓库内的工程裁切版本来自已经使用同一张照片的站内内容包。

- `assets/shared/server-racks-hero.jpg`：1800×1013，JPEG，实际 GitHub blob `f0c57382cc8d6e5405dab4189f2add4c7ae31523`，805727 字节。
- `assets/shared/og-1200x630.jpg`：1200×630，JPEG，实际 GitHub blob `72fc4c15bb962ff592f782a7769e11dc546c4bc5`，308204 字节。
- 图片已从 `yipex-website/public/assets/ai-model-proxy-stablecoin-payments/` 中已存档的同源摄影素材无损复制到此研究包；二进制 blob SHA 两仓保持一致。既有图片的首屏和 1200×630 版本均已通过图像预览核查，没有文字、Logo 或伪造 UI。
- **素材复用披露**：这张照片目前也被另一篇站内 AI 相关文章使用。复用保证授权及工程交付就绪，但降低封面的独特性。负责人未来如果要求每篇封面唯一，可替换为另行下载核验的新摄影，替换前必须同步更改素材清单和冻结 SHA，不让 Codex 擅自自行找图。

## 3. VI 与视觉布局冻结

- 图片自身不改为重度绿滤镜、深色渐变、强发光、复杂立体文字；维持实拍质感。品牌识别通过网站原有暖白 `#FAFCF8`、深墨绿 `#0D2119`、动作绿 `#357E22` 与既有 Inter/PingFang SC 排版完成。
- 复用站内现有 `insightArticlePage` 的 Editorial Hero 图样式，**不做文字覆盖的图片海报**；图文顺序：品牌/栏目及 H1、standfirst、meta → 摄影 Hero → 阅读目录与正文。
- Desktop 采用现有宽版正文容器，Hero 用 1800×1013 比例 / `object-fit: cover`；别用 global `transform:scale`。
- Mobile 以图片比例自适应和容器重排为原则，不能裁掉中心透视线与两侧机架；在 360/375/390/414px 验收后微调 object-position。**目前尚未有网页渲染，因此 Mobile QA 尚未通过。**
- 共享无语言文字的摄影：`assets/shared/`，两版相同，不能给中文图加字而在英文页复用。
- Alt ZH：`数据中心内两排服务器机架与设备的真实摄影，用于说明 AI 推理基础设施`
- Alt EN：`Photograph of server racks and equipment in a data center, illustrating infrastructure for AI inference`
- Caption ZH：`摄影：Brett Sayles / Pexels。示意性数据中心照片，不代表 MEGA 的实际设施或合作关系。`
- Caption EN：`Photo: Brett Sayles / Pexels. Editorial data-center image; it does not depict MEGA’s facilities or imply a partnership.`

## 4. 其他图片决策

- 正文图：**0 张**。正文并没有需要通过图片复核的真实 MEGA 交易界面、已公布合同或实时数据表。
- 封面：**1 张摄影**，共享 ZH/EN。
- OG：**1 张图片裁切**，共享 ZH/EN（站点社媒标题/描述分语言独立，不用叠字图）。
- X/LinkedIn 自定义专题海报：未获本任务授权，不制作。

## 5. 下一 Gate

资料与素材均已冻结，可以写入 Engineering Handoff；工程端必须先复制图片、渲染、按指定视口进行真实 Visual QA。只有正式运行通过才能改变 `BROWSER_QA_NOT_RUN / NOT_DEPLOYED` 状态。
