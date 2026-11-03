# YiPex 官网视觉资产索引

> **V1.1 · 2026-11-03**。本索引整理 YiPex 官网现有标识、视觉组件及图片文件，并链接至原始出处。
> 官网源码仓库：https://github.com/xuejh9-png/yipex-website
> 源码参考 SHA：d9876867befee5ebe91fe75eca2c8960749fb023。新渠道制作时需核对最新版本、图片授权与公开内容。

## 1. 索引字段与素材状态

- **DIRECT_SOURCE**：本次通过 GitHub 直接读取并核对内容，如 SVG 和 CSS。
- **CODE_REFERENCE**：本次读取页面组件/构建脚本，确认其引用方式；不代表所有二进制图片逐字节验收。
- **AUDIT_LISTED**：见官网 scripts/public-image-audit.json 的公开资产清单与指纹；仅作为历史审计记录，不自动等于素材的二次传播授权。
- **REVIEW_BEFORE_REUSE**：必须根据最新版素材、文案、语言和版权逐项确认后才能用于新的公开作品。

## 2. 品牌标识 / Brand Marks

| 源文件（相对官网仓库根） | 用途 / 变体 | 核对结果 |
| --- | --- | --- |
| [public/assets/logo.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo.svg) | 浅色背景正式字标 | 157.3×31.8；Y #8FD629 / 其余 #231F20，勿重绘 |
| [public/assets/logo-white.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo-white.svg) | 深色背景纯白字标 | 原件全白；不是另外设计的绿色 Y + 白色字标 |
| [public/assets/favicon.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/favicon.svg) | 浏览器/小尺寸 Y 图标 | 64×64；和完整版 Logo 是不同适用场景 |
| public/assets/favicon-96.png、public/favicon.ico | 网站图标回退 | 构建脚本有引用；PNG 在 public-image-audit.json 中记录 |

**标志使用**：小尺寸品牌识别可采用现有 favicon；完整版字标及其反白版本应直接调用官方 SVG，输出前按实际尺寸检查。

**字体参考**：网站 body 使用 `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif`。Mac 上中文通常由 PingFang SC 呈现，不把 Noto Sans SC 作为官网已经指定的首选中文字体。V1.1 分享手册采用真实官网中文首页截图展示字形。

## 3. 色彩、字体与版式来源

| 源码 | 覆盖范围 | 提取内容 |
| --- | --- | --- |
| [src/styles/site.css](https://github.com/xuejh9-png/yipex-website/blob/main/src/styles/site.css) | 站点基础 | --bg/--soft/--ink/--green/--deep/--lime/--line；字体栈；通用按钮、导航、网格 |
| [src/styles/home-v65.css](https://github.com/xuejh9-png/yipex-website/blob/main/src/styles/home-v65.css) | 首页视觉层 | --yx-paper/--yx-night/--yx-action/--yx-gutter/--yx-section；光场、深色网络、轨道动效 |
| [src/styles/capability-explorer.css](https://github.com/xuejh9-png/yipex-website/blob/main/src/styles/capability-explorer.css) | 产品能力演示 | 标签切换、节点、路径、状态与手机纵向重排 |
| [src/styles/v73.css](https://github.com/xuejh9-png/yipex-website/blob/main/src/styles/v73.css) | 官网专题与文章扩展 | 文章排版、图表、跨断点与部分场景专用样式 |
| [scripts/build.mjs](https://github.com/xuejh9-png/yipex-website/blob/main/scripts/build.mjs) | 网站构建 | CSS 拼接顺序：site → home-v65 → capability-explorer → v73；后面的覆盖要按具体选择器检查 |

**注意**：官网并没有一个独立、跨媒体批准的 Token JSON。现有变量分层和直接写入的颜色是当前真实实现。新素材应继承其语义，但不要暗改全站 CSS 以迎合文档。

## 4. 业务图形与网站组件

| 视觉家族 | 来源（组件或样式） | 复用建议 |
| --- | --- | --- |
| 首页 Hero 产品与光场 | src/components/home-v73.mjs → hero；home-v65.css | 继承真实界面 + 简洁浮层 + 浅色背景结构 |
| 核心支付/资金轨道 | src/components/money-flow-v73.mjs；home-v65.css | 取路径、节点、连接与光点语法；实际业务流程先校核事实 |
| 产品能力交互图 | src/components/capability-explorer.mjs；capability-explorer.css | 从网页组件按需求导出图像；**不是现成 PNG/SVG 文件** |
| 解决方案图 | src/components/solution-sections.mjs；v73.css | 货物贸易双轨、服务贸易里程碑、全球发薪发散路径各有语义；不要互相套图 |
| 行业轮播图 | src/components/industry-carousel.mjs；src/content/industries.mjs | 统一摄影裁切与展示；版权见 ASSET_SOURCES.md |
| About 动态品牌结束屏 | src/components/about-closing.mjs；v73.css | 深绿弧线、星点、留白的表现形式；仅作为抽象气氛 |
| 全站文章卡片和业务组件 | src/components/ui.mjs；src/pages.mjs | 按已存在卡片及编辑式排版取图形规则，禁止生成假产品模块 |

使用网页组件时，先判断它是不是 **DOM/CSS/JS 实现**；不应把“可截屏”误写成“官网已有可下载源 SVG”。

## 5. 网站图像

| 文件或路径 | 实际用途 | 处理 |
| --- | --- | --- |
| public/assets/product-dashboard-proof-zh-cropped.png | 中文首页真实产品界面（脱敏） | 仅复用已公开版本，禁止改回未脱敏截图 |
| public/assets/product-dashboard-proof-en-cropped.png | 英文对应界面（脱敏） | 不把中文按钮直接套英文图 |
| public/assets/product-accounts-zh.png / product-accounts-en.png | 产品账户界面 | 需核对当前字段与隐私、图片清晰度 |
| public/assets/scene-cargo.jpg | 进出口贸易场景 | 场景摄影，不等于真实 YiPex 客户 |
| public/assets/scene-service.jpg | 服务贸易场景 | 同上 |
| public/assets/scene-payroll.jpg | 全球发薪场景 | 同上 |
| public/assets/scene-import.jpg | 采购/贸易场景 | 使用前核对最新页面引用 |
| public/assets/container-port.jpg | 贸易长文摄影封面 | 复用前核查原始许可和适配尺寸 |
| public/assets/stablecoin-payments-exchange-fiat-payout/01_core_fund_flow.png | 收兑付解释图 | 注意旧版图可能有时效内容；只用现行对外事实 |
| public/assets/stablecoin-payments-exchange-fiat-payout/02_exchange_vs_offramp.png | 机制对比图 | 中英适配、术语和版式需复验 |
| public/assets/stablecoin-payments-exchange-fiat-payout/03_goods_trade_dual_flow.png | 贸易双轨图 | 保持信息流/资金流区别 |
| public/assets/stablecoin-payments-exchange-fiat-payout/04_hero_simplified_flow.png | 文章首屏流程图 | 复用需确认是当前公开版 |
| public/assets/stablecoin-payments-exchange-fiat-payout/04_hero_simplified_flow_en.png | 英文首屏流程图 | 不用中文图叠英文文本 |

截图与文章图包含业务内容；仅作为**可用来源线索**，重新发布前必须逐张做隐私、图内文字和当期公开口径 QA，不能把素材被收录在索引中误当成已批准可直接对外复发。

## 6. 行业图库：现有 8 类照片及移动端版本

目录由组件代码确认：
**public/assets/website-refresh/industries/{key}/desktop.jpg**
与
**public/assets/website-refresh/industries/{key}/mobile.jpg**

| 业务类型 | key |
| --- | --- |
| 进出口贸易 | import-export |
| 代采 | sourcing |
| 供应链 | supply-chain |
| 跨境电商 | cross-border-ecommerce |
| 服务贸易 | service-trade |
| 软件 / IT 服务 | software-it |
| 广告 / 营销 | advertising-marketing |
| 高端制造 / 电子产品 | advanced-manufacturing-electronics |

- 真实映射与图像标签见 [src/content/industries.mjs](https://github.com/xuejh9-png/yipex-website/blob/main/src/content/industries.mjs)。
- 原图出处、Pexels 作者/页面与具体加工记录见 [ASSET_SOURCES.md](https://github.com/xuejh9-png/yipex-website/blob/main/ASSET_SOURCES.md)。
- 画面统一裁切/调色参数记录见 **public/assets/website-refresh/industries-grading.json**。本索引未逐字节重核这些 JPEG 与 grading JSON。
- 既有授权记录不等于可暗示图中人物代表真实 YiPex 客户、已成交企业、投资方或合作方；不能建立这样的文字搭配。

## 7. 来源与使用风险

**直接可复用的品牌基础**：Logo SVG、CSS 规则、已有组件语法。

**需要 QA 的媒体内容**：照片、产品截图、文章图、数字、合作伙伴相关标识、币种文字、客户案例。对外传播不能让历史图带出过期声明。本轮官网当前公开规则仅展示 USDC；这是独立的产品公开决策，不是 Logo/配色规则。

**无需复制入本仓库**：原始 PNG/JPG/SVG、CSS/JS、图层源文件。Context Hub 只做目录和指针。将来如需独立导出为宣传素材，应在受控源素材基础上派生，并记录日期、尺寸、语言、是否发布与授权。

## 8. 机器可读补充清单

[**YIPEX_WEBSITE_ASSETS_V1.0.json**](YIPEX_WEBSITE_ASSETS_V1.0.json) 是本索引的可程序化扩展：官网 2026-10-23 图片审计 46 条、需版本化路径 21 条加上 3 个正式 SVG 标识，去重后 **61 条路径**。每条保留来源路径、资产类型、语言线索、历史 SHA-256（如有）、官网仓库链接和复用前复审标记。部分历史目录名称含 USDT，不等于可重新发布；必须执行当期公开事实检查。JSON 只是来源索引，绝不把历史图像自动标为当前公开可用。

## 8. 缺口 / 后续 QA

本次没有执行全仓库递归文件树盘点、二进制逐字节检查、图片全屏视觉 QA、外部许可现状复核、印刷试色、社媒/公众号模板验收。索引为**高价值已核实入口清单**，不是穷尽所有资产的完整 catalog。

未完成事项：新渠道统一导出规则、手机小图可读性、跨语言图文字、所有素材是否仍被现行公开页面引用、许可与肖像风险复核。保持“待验收”，不把缺口写成已完成。