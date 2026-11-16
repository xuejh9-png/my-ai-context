# YiPex 品牌视觉规范

**版本：V1.1 · 2026-11-03**  
**来源：** [yipex.tech](https://yipex.tech/zh/) 与官网源码 `yipex-website`。  
**用途：** 统一设计、运营、内容、销售等团队对 YiPex 视觉资产的使用方式。

## 01 品牌视觉概览

YiPex 官网以暖白与淡绿为基础，配合深墨绿模块与亮绿色标识，体现专业、克制且易于阅读的企业金融科技视觉形态。主要特征为：

- **明亮的内容空间：** 浅色大面积留白，绿色强调主要信息。
- **深色场景层次：** 资金路径、全球连接及品牌收尾使用深墨绿建立对比。
- **编辑式排版：** 清晰的大标题、眉题、段落、数字和注释层级。
- **连接视觉：** 由轨道、节点、曲线和流动光点形成的动态视觉语言。
- **真实业务材料：** 脱敏产品截图、贸易摄影和结构化机制图根据内容用途配合使用。

## 02 品牌标志

| 官方版本 | 文件 | 标准属性与应用 |
| --- | --- | --- |
| 标准字标 | [logo.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo.svg) | `157.3×31.8` SVG viewBox；Y 为 `#8FD629`，其余字母为 `#231F20`，用于适合其对比度的浅色背景 |
| 反白字标 | [logo-white.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo-white.svg) | 字形全白 `#FFFFFF`，用于深色背景 |
| Y 图标 | [favicon.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/favicon.svg) | `64×64`，用作官网 Favicon 与相近的小尺寸品牌识别 |

使用时应直接调用现有官方原始 SVG，保留字形、颜色、比例和必要留白。**2026-11-10 收录的 52 页《YiPex Brand Guidelines V1.0》进一步规定：完整字标最小宽度 120 CSS px；Y 图标最小宽度 24 CSS px；Logo 四周最小安全空间为实际字标高度 H 的 0.5H。**不同终端与实际印刷的最终可读性仍需按具体介质核验。

## 2026-11-16 · YiPex AI 图像品牌 VI 强制规则

**凡涉及 YiPex 的图像必须严格遵循现行 VI。** 无论 X、官网、公众号、LinkedIn、商务 Deck/PDF 或销售资料，图中如出现 YiPex/YIPEX 名称、完整 Logo、Y 图标、品牌头像、徽记、专属辅助图形或产品视觉，都必须使用官方品牌资产，不得由 AI 绘制、拼写、模仿、重组或自行变更标识。

- 浅底完整字标：[官方 logo.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo.svg)，**绿色 Y + 深色其余字母**；深底完整字标：[官方 logo-white.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo-white.svg)，**全部白色**，不可拼接成绿 Y + 白字。
- 小尺寸品牌标志用[官方 favicon.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/favicon.svg)或特定渠道已批准的头像原图；禁止普通文字 Y、生成式假 Logo、随机硬币或通用功能图标冒充 YiPex 官方图标。
- 标准字标约 4.95:1 等比缩放；完整标志最小 120 CSS px、Y 图标最小 24 CSS px；字标四周安全空间至少实际高度 H 的 0.5H。按 VI 选择背景、品牌色、字体、对比度；非品牌功能图标应统一线宽、大小及图形语法。
- **生产流程**：先确认图是否需要品牌 → 从官方仓库取得准确 SVG/批准头像原图 → AI 只制作不含品牌标识的新闻/场景/概念层 → 用确定性排版后期叠加真实 Logo、Y 图标与核实文字 → 核对原件、形状、色彩、比例、尺寸、安全区及 X 缩略图。
- **硬门槛**：品牌要素不一致、没有官方文件、AI 自造标志或无法验证时，记为 `BRAND_QA_BLOCKED`，不得进入 `PUBLISH_READY`；不以整体视觉评分、负责人对风格的认可或新闻内容通过抵消失败。
- 品牌 VI 审核**不代替**事实、合规公开口径、版权、产品截图隐私或发布授权审核。此处不另造新 VI，也不改变现有新闻运营/工作台流程。

## 03 色彩系统

### 基础样式：`src/styles/site.css`

| 变量 | 色值 | 应用 |
| --- | --- | --- |
| `--bg` | `#FAFCF8` | 主页面背景 |
| `--soft` | `#F1F7EC` | 浅绿辅助区域 |
| `--soft2` | `#E5F0DD` | 浅绿表面 |
| `--ink` | `#17271C` | 标题及正文深色文字 |
| `--text` | `#4C5C4C` | 正文辅助文字 |
| `--muted` | `#637360` | 次级信息 |
| `--green` | `#4AA52E` | 部分绿色强调 |
| `--deep` | `#2E7A1B` | 深绿强调、链接及按钮 |
| `--lime` | `#8FD629` | 品牌亮绿 |
| `--line` | `#DFE8D9` | 细分割线 |
| `--white` | `#FFFFFF` | 白色背景与文字 |

### 官网视觉扩展：`src/styles/home-v65.css`

| 变量 | 色值 | 应用 |
| --- | --- | --- |
| `--yx-paper` | `#FAFCF8` | 首页背景 |
| `--yx-ivory` | `#F6F8F1` | 浅色辅助层 |
| `--yx-forest` | `#173528` | 深绿文字 |
| `--yx-night` | `#0D2119` | 深色品牌区域 |
| `--yx-action` | `#357E22` | 首页行动强调 |
| `--yx-lime` | `#8FD629` | 高亮元素 |
| `--yx-hairline` | `#DCE5D6` | 细线与边界 |

各绿色用于不同界面语境，并非单一色值的重复命名。品牌 Logo 中的黑色 `#231F20` 与网页正文深色也分别保留原用途。具体文字配色依据背景对比度选择，亮绿主要用于标识和强调元素。

## 04 字体与排版

**官网实际 CSS 字体栈：**

```css
font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI",
             "PingFang SC", "Microsoft YaHei", sans-serif;
```

- **英文与数字：** Inter 优先，随后由设备系统字体提供回退。
- **中文：** 在 Mac 上通常由 PingFang SC 显示；Windows 根据系统字体及浏览器回退。实际字形会随设备和已安装字体变化。
- **正文：** 基础 `line-height: 1.7`。
- **标题：** 基础 `line-height: 1.2`、`font-weight: 650`、`letter-spacing: -.045em`，首页 Hero 等组件存在局部覆盖。
- **基础字号：** H1 `clamp(38px, 4.5vw, 66px)`；H2 `clamp(30px, 3.1vw, 45px)`；各页面存在专门适配。
- **版心：** 基础 `.wrap` 最大宽度 1240px；首页视觉层另使用 1260px 与不同间距。

展示字体和排版层级时，应引用当前官网实际画面；在离线生成 PDF 的环境中若没有 PingFang SC，中文说明可能出现替代字形，不能将其当作官网统一字体设计。

## 05 图形语言与视觉元素

| 类别 | 现有素材/组件来源 | 典型应用 |
| --- | --- | --- |
| 首页浅底光场与产品主视觉 | `src/components/home-v73.mjs`, `src/styles/home-v65.css` | 产品与品牌介绍 |
| 资金路径及移动光点 | `src/components/money-flow-v73.mjs` | 支付路径说明 |
| 产品能力节点图 | `src/components/capability-explorer.mjs` | 能力与通道关系 |
| 解决方案机制图 | `src/components/solution-sections.mjs` | 贸易双轨、里程碑、发薪路径 |
| 深色动态品牌场景 | `src/components/about-closing.mjs` | 品牌结尾与重点内容 |
| 行业照片 | `public/assets/website-refresh/industries/` | 场景文章与解决方案 |

轨道、节点、曲线和光点可以体现品牌连接主题；当图示承担具体业务解释时，节点顺序、币种、国家及通道信息必须依据有效公开材料检查。网页动态组件并不必然存在对应的独立 SVG 素材。

## 06 图像应用

- **产品图像：** 使用当前公开、已脱敏的真实产品界面。
- **业务摄影：** 使用官网既有照片，复核授权，人物图像不得形成未经证实的客户或合作伙伴关系暗示。
- **流程图表：** 依据当前业务内容调整，并检查中文/英文标注、小尺寸可读性。
- **数据可视化：** 仅使用已核实的数据、定义与来源。
- **装饰画面：** 沿用浅绿背景、深绿区块及连接图形，不将抽象光效当作业务事实。

## 07 常用媒介

| 媒介 | 建议表达 | 验收重点 |
| --- | --- | --- |
| 官网文章 | 与文章主题相符的实拍图或清晰机制图 | 主题相关、图像合法、移动可读 |
| X | 重点信息突出，适应较小观看面积 | 单图信息密度与可读性 |
| LinkedIn | 结构化图文或信息图 | 数据、标注及图片来源 |
| 公众号 | 封面和正文插图结合阅读节奏 | 移动端排版和中文字形 |
| 商务资料 | 官方标志、清晰数据和产品截图 | 事实准确、版面一致 |

## 08 资料与维护

完整视觉源路径见 [资产索引](YIPEX_VISUAL_ASSET_INDEX_V1.0.md) 与 [机器目录](YIPEX_WEBSITE_ASSETS_V1.0.json)。使用新渠道时，可按 [素材制作与复用指引](YIPEX_AI_VISUAL_REUSE_V1.0.md) 查找素材并记录发布审核。

**资料范围：** 当前官网及 GitHub 源码，不包含历史 Deck 或内容工作台作为视觉基准。PDF/Word 分享版 V1.1 的字体示例采用真实官网截图；跨渠道、印刷与全部图片版权核验需在实际使用场景完成。本次没有修改官网源码或生产部署。


## 09 视觉识别系统 V1.0（52 页）补充 · 2026-11-10

**来源与版本边界：** 负责人于 2026-11-10 提供《YiPex VI Brand Guidelines V1.0》（封面版本 V1.0，2026.11，52 页），该文件与 2026-11-03 已整理的**素材共享包 V1.1**是两种不同交付物；不能因版本号倒序就默认为互相替代。原版 PDF SHA-256：`840aa27bda11d8dcc8bfa81c2290ff581ad10203b00fb4fa939d82deb9080feb`。**GitHub 当前仅存结构化文字规范，原始 52 页 PDF 二进制文件尚未上传**，不得称其已在库。

- **Logo（原手册第 5–9 页）：** 浅底标准字标为绿 Y + 黑字标；深底必须使用现有 [logo-white.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo-white.svg) 官方全白反白版。禁重绘、禁拉伸、禁用普通文字替代。
- **色彩（第 10–12 页）：** 亮绿 `#8FD629`、品牌深底 Brand Night `#0D2119`、行动 `#357E22`、深绿文字 `#173528`、暖白 `#FAFCF8`、淡绿 `#F1F7EC` / `#E5F0DD`、字标黑 `#231F20`。亮绿在白底小字静态对比度仅约 1.78:1，不用于正文；深底需要高对比字色。
- **字体系（第 13–14 页）：** 英文 Inter 优先，中文系统 PingFang SC 优先，沿用现有官网 CSS 字体栈。Display 48–64、Section 30–45、Body 14–16、Label 10–12 是跨媒介示意层级，不强行套用 A4 商务材料。
- **辅助图形（第 15–17 页）：** 路径、轨道、节点/汇合；画面一般只选一种主视觉语法，动态装饰不冒充真实资金流或事实。

**工程消费入口：** [官网仓库中的 VI V1.0 工程版](https://github.com/xuejh9-png/yipex-website/blob/main/docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md)。此页保留品牌资产事实源，工程版仅整理通用视觉规范；如有冲突，以当前负责人明确要求与官方标志源文件为先，不自动合并规则。
