# Circle CPN｜Stage 10–11 视觉选择、唯一性检查与资产交接

**执行日期**：2026-11-16  
**阶段状态**：`VISUAL_DIRECTION_SELECTED / ORIGINAL_SVG_ASSETS_COMMITTED / SVG_STATIC_QA_PASS / OG_PNG_PENDING / BROWSER_VISUAL_QA_PENDING / NOT_DEPLOYED`

## 1. Visual Need：为什么要画，不是为了凑图

这篇正文真正需要可视化的只有两件事：

1. **封面 / Hero**：一眼表达“跨境支付不仅是链上转账，还需机构协调和本地交付”。采用通用抽象的支付路径图，不把真实银行、Circle、Tazapay、YiPex 的 Logo 放在一起暗示已合作；不使用数字 580 亿作为视觉效果的虚构交易证明。
2. **第二章机制图**：只解释 **典型** CPN 机构互联模式的 OFI / CPN / BFI 角色分工。此图是“概念/责任协调示意”，不是具有法律约束力的完整 Custody、清算或资金流动图，不扩展为 Managed Payments 所有模式。

不新增本文无法证实的“全球线路地图”或“各国家本地通道覆盖图”；没有真实数据就不制作有数值的网络性能图表。

## 2. 搜索检索与去重记录

- 本轮已检索 Pexels / Unsplash 的“城市夜间立交 / 支付网络”的真实环境摄影，候选例子包括：
  - Ruiyang Zhang / Pexels：https://www.pexels.com/photo/cars-driving-on-urban-highway-in-evening-3717242/
  - Raj Manohar / Pexels：https://www.pexels.com/photo/aerial-night-view-of-city-highway-interchange-37684211/
- Pexels 原站许可证：https://www.pexels.com/license/；商业网站使用原则上可行，但不得暗示照片中的主体为公司合作方。
- GitHub `yipex-website/ASSET_SOURCES.md` 记录的此前行业卡片、港口物流、机房、迪拜金融区、办公空间等实拍素材已使用；本次不能复用。
- **最终方案不使用候选摄影图**：道路立交的隐喻与机构网络之间仍有歧义，而且官网已有很多图库式照片。采用 **此次为 CPN 独立创作的自包含 SVG**，不是曾经用过的图，不依赖图库许可、图床、外部图片或者图标/CDN 字体。
- 版权/来源：原创编辑性几何概念插画，图中不含人物/商标/未经确认的合作 Logo。使用场景为 YiPex 网站文章；不是 Circle 官方架构图。

## 3. 六张真实资产已经上传到 `yipex-website/main`

**目录**：[官网资产目录](https://github.com/xuejh9-png/yipex-website/tree/main/public/assets/circle-cpn-58b-cross-border-payments-last-mile)

| 用途 | 路径（相对此目录） | 分辨率 | 已验证 blob SHA |
| --- | --- | --- | --- |
| 正文 Hero | `hero-last-mile-network.svg` | 1600 × 1000 | `96705a1fafc07736acad9ee3fcbe8b08b3a17dad` |
| 分享图 SVG 编辑源 | `og-last-mile-network.svg` | 1200 × 630 | `70c0d20c7ba86bc05a6cf4a4a6a22660648facbd` |
| 流程图中文桌面 | `ofi-cpn-bfi-flow-zh-desktop.svg` | 1440 × 470 | `b9238222af36f63890bc439cec8a5cf00a9e764c` |
| 流程图中文手机 | `ofi-cpn-bfi-flow-zh-mobile.svg` | 720 × 1150 | `c3c6a607410e766aa0ce96c446c69480601f404b` |
| 流程图英文桌面 | `ofi-cpn-bfi-flow-en-desktop.svg` | 1440 × 470 | `65caa3f871e068bec7c31d3df2a40a401cd5fa37` |
| 流程图英文手机 | `ofi-cpn-bfi-flow-en-mobile.svg` | 720 × 1150 | `36dcff12f16f53cf8fee324429f4a9400ea43f9f` |

此外已上传：
- [素材 README（含 alt、版权与使用说明）](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/circle-cpn-58b-cross-border-payments-last-mile/README.md)
- [OG SVG → PNG 转换脚本](https://github.com/xuejh9-png/yipex-website/blob/main/scripts/render-circle-cpn-og.py)

**重要**：`og-last-mile-network.png` **尚未生成/上传**。脚本已在 GitHub，可由后续工程 Agent 在工作树执行、校验并将生成的二进制 PNG 提交。SVG 不是已经通过全部 X/LinkedIn/微信 OG 抓取兼容性测试的分享图，不可直接标记 `OG_READY`。

## 4. SVG 静态校验实测

本轮通过 GitHub 连接器**回读**以上六张实际 SVG（不是仅依据提交返回）。逐张检测：
- 根 `svg` 标签及嵌套 SVG / defs / gradient / circle / path / text 元素标签配对：**6 / 6 PASS**（静态栈检查，不是完整 XML parser）。
- 文件内容中 `<script>`、`<foreignObject>`、`href=`、`src=`、外部图像依赖、禁止币种资产词：**0 命中**。
- 六份文件 Blob SHA 均不同；Hero 与 OG 使用不同画布裁切，EN / ZH 流程图使用对应文字。
- SVG 视觉色包含 `#8fd629`（从官网 logo.svg 直接检查的品牌亮绿）；没有试图替换 YiPex 原 Logo。
- 适配技术画布尺寸存在：Hero 1600×1000；OG 1200×630；流程图 desktop 1440×470、mobile 720×1150。

**未执行并不得写作 PASS**：SVG 的真实浏览器截图/视觉观感、实际字体回退下文字截断、360/375/390/414 px 移动端；OG PNG 生成及真实社交分享爬虫抓取、资源缓存和网站构建。

## 5. 实施与关联规则

**Hero**：
- `hero.asset = "circle-cpn-58b-cross-border-payments-last-mile/hero-last-mile-network.svg"`
- intrinsic `width=1600`, `height=1000`; `object-fit:cover`。页面给出中英 alt，对公众明确为概念图，不描述成 Circle 或 YiPex 实际支付系统截图。
- 不在图片内部增加日期、金额或含特定服务国家的文案，让视觉长期可复用但不会复用到其它文章。

**第二章机构互联图**：
- 图前后紧邻已批准正文关于 OFI/CPN/BFI 的段落，并加“示意，Managed Payments 采用不同安排”图注。
- `<picture>` 在 `(max-width: 640px)` 选择同语言 `-mobile.svg`，否则选 `-desktop.svg`；桌面图和手机图有不同实际画布比。
- 图表不是具有法律约束的资金流说明，不应增加“Circle 持有所有资金”“BFI 覆盖所有市场”“YiPex 为 CPN BFI”等断言。

**OG**：
- 真正部署时必须以 `og-last-mile-network.png` (1200 × 630) 做 `schemaImage` / `og:image` / Twitter 大图，不能将 `.svg` 直接替代社交分享 PNG。
- 执行 [render-circle-cpn-og.py](https://github.com/xuejh9-png/yipex-website/blob/main/scripts/render-circle-cpn-og.py) 并提交 PNG；失败时必须停下，不能静默复用之前文章的 OG。
- 图片、备案与版权相互独立，不借用任何已在站内出现过的照片源。

## 6. 下一 Gate：工程实现

- 正文源只用 [中文公开清洁稿](16_Public_Article_ZH_CLEAN.md) 和 [英文公开清洁稿](17_Public_Article_EN_CLEAN.md)。
- SEO/GEO 直接读 [中文](12_SEO_GEO_ZH.md) / [英文](13_SEO_GEO_EN.md)，共享 slug `circle-cpn-58b-cross-border-payments-last-mile`，`schemaFAQ:false`。
- 执行前先读 `yipex-website/AGENTS.md`、本篇 Stage 7/8/9 和 [本视觉资产 README](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/circle-cpn-58b-cross-border-payments-last-mile/README.md)；不得自主改写已批准的商业论证。
- 修改源码与构建后做双语静态内容对比、来源、移动端、OG 和 CTA 测试。真实浏览器验收未完成不能发布。
- 本轮**没有修改官网页面代码或部署**，当前仅为 GitHub 资产与工程材料准备完成。
