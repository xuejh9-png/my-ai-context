# 工程实施交接｜仅在发布批准/公开口径明确后启动

## 目标
把本工作区现有中英文内容、双语SEO、视觉文件和来源许可准确接入既有 yipex-website 文章结构。复用站点现有 long-form article/FAQ/CTA 组件和视觉体系，禁止建立第二份独立站点或让工程Agent重写正文。

## 输入
- ZH: [07_Article_ZH_V1.1_REVISED.md](./07_Article_ZH_V1.1_REVISED.md)
- EN: [08_Article_EN_V1_LOCALIZED.md](./08_Article_EN_V1_LOCALIZED.md)
- SEO: [09_SEO_GEO_ZH.md](./09_SEO_GEO_ZH.md) + [10_SEO_GEO_EN.md](./10_SEO_GEO_EN.md)
- [Terminology](./11_Bilingual_Terminology_Glossary.md)
- [Visual assets](./12_Visual_Asset_Manifest.md) + [License evidence](./13_Source_License_Manifest.md) + [Placement](./14_Material_Placement_Map.md)
- Root: my-ai-context/projects/yipex/DECISIONS.md (especially D-074/D-076) + yipex-website AGENTS.md + SYNC_PROTOCOL.md

## 当前硬停止条件
1. 二审只判CONDITIONAL_PASS；当前中文V1.1、英文V1尚处修订候选，**未获负责人最终正文确认**。
2. D-074“官网仅展示USDC”的公开口径与本篇对第三方EURC/EURCV的行业分析存在解释边界；**待明确可以在行业新闻中客观提及，不可自行默认为例外**。
3. HERO-01仅选定可授权来源，二进制未导入，也未在实际页面进行图片QA。
4. 未跑网站真实构建/浏览器/移动QA；不能以GitHub文件存在作为批准上线条件。

## 解锁后实施步骤（执行Agent权限内）
A. 读取站点最新main和现行文章渲染方式；锁定实际源码SHA、路径和影响范围，先完成无误的diff计划。\nB. 把ZH/EN正文、双语元信息、图片语言映射接入现有组件；不新增公司能力、合作关系、牌照声明。\nC. 获取HERO-01 Commons高清原图，核对license与署名，按需压缩、变体和记录hash；如不能安全获取，则使用站点既有合规场景摄影或不放Hero，不以低质AI替代。\nD. 采用现存assets中的4个SVG并按屏幕尺寸/语言路由正确切换；保证图注和图片alt准确。\nE. 检查实际页面内容与来源、FAQ/schema可见一致性、URL/canonical/hreflang、OG图、内部链接和CTA→表单→CRM来源上下文。\nF. 真实桌面 + 360/375/390/414px移动端 × ZH/EN Browser QA，检查文字、空白、换行、图注、图表可读性、横向溢出；不通过则修复。\nG. 按 D-071 的既有授权边界处理**已经批准的官网内容**。所有真实构建/部署/线上回读证据写入追加式 handoff；失败不可记发布成功。

## Do not
不自行修改标题、事实结论、英文专业术语、配图来源、重要数字；不调用未批准付费服务、不修改CRM或增长工作台、不允许未核准币种出现在公司公开支持范围；不采用全局CSS缩放、未许可图片或未脱敏截图。
