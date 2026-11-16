# YiPex｜X 新闻封面视觉策划规约 / Future Skill Spec V1.0

> 2026-11-16 · **当前为人工运营可执行的视觉策划规约（DOCUMENTED / PILOT）**，并非已安装的 Agent Skill、自动化发布器或获得事实审查通过的封面模板。
> 当前 X 总体战略入口：[V1.6](YIPEX_X_NEWS_LED_BUSINESS_EDITORIAL_20261116_V1.6.md)；视觉权威：[现行 VI](brand/YIPEX_BRAND_GUIDELINES_V1.0.md)及[官网工程版 52 页 VI 摘要](https://github.com/xuejh9-png/yipex-website/blob/main/docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md)；已撤销旧巴西样张作为可复用视觉参考的地位。

## 1. 目标与边界

**新闻封面 = 事实正确的视觉化编辑判断，不是“画一张好看的 Crypto 图”。**

目标读者：B2B 跨境支付、支付基础设施、企业资金管理、风控/合规相关角色。读者在 X 信息流中浏览 2–3 秒，应从**主体 + 发生的动作 + 业务含义/疑问**至少理解事件主题。不要求封面单独讲完新闻所有细节；事实、链接与限制条件仍由帖文及原始来源承接。

此规约仅处理 **X 视觉策划和人工生图**；新闻是否发布、Owned/Quote/Repost 决策仍由 X 战略 V1.6 / D-079 控制。没有阅读价值的新闻不强制配图。**不得把此文档当作网站设计/SEO/CRM 的新规则，也不修改 YiPex 工作台源码。**

## 2. 规划必须先于生成（Visual Planning Gate）

每次需要图的新闻，AI 在调用生图之前必须先在内部完成以下六项；仅在决策复杂/高风险时向负责人展示简版策划，避免每篇产生形式化审批：

1. **事实卡（Evidence Card）**：事件主体、行为、对象、时间/地域、法律或监管状态、已确认/媒体转述/推测及原始链接；一手原文无法取得，保持“reportedly / according to ...”而非升级为正式监管结论。
2. **单句视觉主张（Visual Thesis）**：封面到底要帮助读者理解哪一句话？例如“巴西监管官员对稳定币跨境汇款路径提出资金追踪疑虑”，而不是“加密金融未来”。
3. **视觉语义拓扑（Information Topology）**：选择**一个**最适合事实的结构：主体→动作、对比、前后变化、地图定位、真实流程、风险检查点或关系网络。禁止为了好看虚构监管流程、资金流、顺序、价值方向或主体之间的实际关联。
4. **关键画面实体（1–3 个）**：必须在原文中有依据。国家/机构/币种/品牌 Logo 若未确认、无对应原始授权或会引起错误归因，改为更中性的对象；地理地图准确，不能把艺术示意当作事实地图。
5. **视觉优先级**：主视觉和事件标题优先，其次极短解释。画面中的 Logo、新闻主体与字词不得由模型自由拼写或伪造。默认英文，X 横图 **16:9**，原生按目标裁切生成，不能粗暴拉伸。
6. **引用参考**：优先查看 2–3 个相近的高质量金融新闻/信息图**结构**及现行 YiPex VI。参考图只供理解构图、信息密度、风格，不复制媒体图片、受版权保护的版式细节或第三方标识。

**规划输出的最小规格**（内部生成，必要时展示）：
- 读者看到图后应该复述的一句话；
- 已确认主体、核心动作及必须避免的错误联想；
- 一个构图描述（主体位置、视觉动作、标题位置）、一个英文标题及短副标题；
- 已授权品牌素材来源；是否适合生图、需不需要后期排版；
- 图的概念示意标识/事实引用要求。

若 Visual Thesis 无法用一句话说清，先重写分析，不直接生成“绿色硬币 + 地球 + 霓虹数据流”。

## 3. 参考检索与 Skill 的正确分工

以下是**外部候选**，不是 YiPex 已安装能力或必须接入的依赖；正式启用前需由执行工具实际确认兼容性和质量。

- **Editorial Infographics**：https://github.com/aosoficial/agent-infographic-skill — 借鉴其 *source → evidence → takeaway → topology → art direction → render → thumbnail QA → receipt*；优先用于事实到视觉语义转换、版式结构、反模板化质检。
- **baoyu-cover-image**：https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-cover-image — 借鉴 Type × Palette × Rendering × Text × Mood 五维封面规划、画幅、文字密度和项目级配置；不机械套用其预设风格覆盖 YiPex VI。
- **ChatGPT Image Generation**：执行真实视觉生成/编辑，并通过参考图进行局部迭代；它本身不证明事件被正确解读。
- **Canva/确定性排版工具**：更适合最后将**现成官方 Logo SVG**、精确英文标题、日期、来源与边距套到成图上；不能靠 AI 重绘官方 YIPEX 字标。是否连接 Canva 与工作流落地属于后续选择，不是本轮工程需求。

**优先级：事实和画面叙事 > 品牌适配 > 生图质量 > 使用哪个模型/Skill。** 不要为了 Skill 而增加串行节点。

## 4. YiPex 视觉方向：继承已批准 VI，限制 AI 自由发挥

## 2026-11-16 · YiPex AI 图像品牌 VI 强制规则

**凡涉及 YiPex 的图像必须严格遵循现行 VI。** 无论 X、官网、公众号、LinkedIn、商务 Deck/PDF 或销售资料，图中如出现 YiPex/YIPEX 名称、完整 Logo、Y 图标、品牌头像、徽记、专属辅助图形或产品视觉，都必须使用官方品牌资产，不得由 AI 绘制、拼写、模仿、重组或自行变更标识。

- 浅底完整字标：[官方 logo.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo.svg)，**绿色 Y + 深色其余字母**；深底完整字标：[官方 logo-white.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/logo-white.svg)，**全部白色**，不可拼接成绿 Y + 白字。
- 小尺寸品牌标志用[官方 favicon.svg](https://github.com/xuejh9-png/yipex-website/blob/main/public/assets/favicon.svg)或特定渠道已批准的头像原图；禁止普通文字 Y、生成式假 Logo、随机硬币或通用功能图标冒充 YiPex 官方图标。
- 标准字标约 4.95:1 等比缩放；完整标志最小 120 CSS px、Y 图标最小 24 CSS px；字标四周安全空间至少实际高度 H 的 0.5H。按 VI 选择背景、品牌色、字体、对比度；非品牌功能图标应统一线宽、大小及图形语法。
- **生产流程**：先确认图是否需要品牌 → 从官方仓库取得准确 SVG/批准头像原图 → AI 只制作不含品牌标识的新闻/场景/概念层 → 用确定性排版后期叠加真实 Logo、Y 图标与核实文字 → 核对原件、形状、色彩、比例、尺寸、安全区及 X 缩略图。
- **硬门槛**：品牌要素不一致、没有官方文件、AI 自造标志或无法验证时，记为 `BRAND_QA_BLOCKED`，不得进入 `PUBLISH_READY`；不以整体视觉评分、负责人对风格的认可或新闻内容通过抵消失败。
- 品牌 VI 审核**不代替**事实、合规公开口径、版权、产品截图隐私或发布授权审核。此处不另造新 VI，也不改变现有新闻运营/工作台流程。


- 当前 VI 为暖白 / 深墨绿 / 亮绿色，优先用官方 Logo 源文件。部分已确认网页色：Brand Night `#0D2119`、Paper `#FAFCF8`、正文深绿 `#173528`、亮绿 `#8FD629`；英文 Inter 优先。正式 Logo、尺寸、安全空间详见 VI。
- 封面坚持专业、克制、清晰的编辑风格；不因为某张已退役样张看起来不错就建立新的 VI，也不让 AI 重绘品牌图标。
- 允许针对具体新闻改变构图：监管→证据审查/边界，资金安全→风险入口/隔离和检查点，汇率/流动性→有证据的对比，付款机制→准确的层级/路径。不要将所有新闻复制成“国家地图 + 代币 + 放大镜 + 地球”。
- 当准确的数值、时间线、真实流程、官方标识或复杂文字是主信息时，用**确定性 SVG / HTML / 正式信息图**而不是纯文生图；生图可只负责背景/隐喻层，文本及 Logo 后期准确叠加。
- 新闻图中的币种符号必须与报道对应；**不允许给泛指 stablecoins 的新闻随意加入 Tether/USDT 标识**。不得从旧公开 Deck 恢复 YiPex 对外 USDT 产品能力承诺（D-074）。

## 5. 生图指令的构成

建议对话内先形成上面 Visual Brief，再让生图工具执行，而不是把整篇新闻与“高端大气”混在一条 Prompt 中。

**主指令模板（替换方括号内容，先完成策划再调用生图）：**

> Create a 16:9 English editorial news cover for YiPex's institutional B2B cross-border payments X account. The verified event is [event] on [date], reported by [primary or attributed source]. The viewer should understand in 2–3 seconds: [visual thesis]. Use exactly one primary information structure: [topology]. Main visible subjects: [1–3 verified entities]. Depict the action as [fact-grounded visual relation], with no invented financial routes, regulatory decisions, or brand affiliations. Compose with substantial negative space, a focused headline area, precise visual hierarchy and YiPex's approved warm off-white / deep-green palette. Headline: [factually cautious English title]; optional subline: [short takeaway]. Avoid decorative floating coins, random circuits, cinematic neon, unrelated Earth globes, fake dashboards and fake official seals. Leave the brand mark area empty for later compositing of YiPex's real logo SVG. This is an editorial illustration, not a documentary photograph or official visual record.

如文生图工具对文字/复杂图形不稳定，可先请求**无字主体图**，随后由设计排版工具准确叠加标题、Logo、来源。最终不需要每篇暴露长 Prompt；对话直接交付图 + 英文帖文 + 来源与状态。

## 6. 发布前 Visual QA（硬门槛 + 轻量评分）

**硬门槛，任一失败即不可标记 PUBLISH_READY：**
- 事实：图中的机构、地区、资产、数量、法律状态、因果、顺序和箭头与源证据一致，所有引语/观点有归属；无“已正式禁止”或“洗钱已成立”等无法证明的结论。
- 身份：凡涉及 YiPex 的 Logo、Y 图标、品牌文字与已批准 VI/官方原件完全一致，AI 自绘、拼错、变形、混用深浅底标识一票否决，状态为 `BRAND_QA_BLOCKED`。
- 权利：不盗用新闻照片和第三方版权图，不冒充现场或官方截图；根据展示方式必要时标注 *Illustration*。
- 准确性：英文标题拼写、币种、地图、机构名称正确；不带出未批准产品 Claim。
- 渠道：手机 X 信息流缩略图清楚，16:9 裁切不丢失主旨；颜色和对比度适合缩小阅读。

**5 维评分（每项 0/1/2；建议试行 ≥8/10，非历史验证阈值）**：事件识别速度、事实可信性、品牌一致性、缩略图层级、原创信息增量。记录最重要的 1–2 个缺陷并做定向修改，不盲目换模型/重绘三次。

**最低成功定义**：负责人一眼能说出“谁 + 做了什么”，不需要读 X 主帖才能理解图的主旨；真实新闻事实正确；不把参考图当作已批准正式资产。

## 7. 旧图退役与质量反例

旧巴西样张和参考文档已从当前资产库移除。不得把历史样张当作可用模板。保留的通用 QA 教训是：稳定币泛称不能添加无证据的币种商标，概念箭头不能冒充真实交易或监管流程，AI 绘制的近似 YIPEX/Y 不是官方 Logo。

## 8. 轻量验收与后续抽象

先以真实新闻做 **5 张非同构封面**：监管、风险事件、流动性、机构合作、企业付款机制。记录原始来源、Visual Thesis、生成用时、修订次数、事实错误、用户审核结论、是否发布 URL；有真实帖后再观察目标业务角色互动，不以点赞/生图数当最终业务结果。

当样本表明规划简报能**实质性减少返工和事实错误**时，才考虑包装成可安装 Skill；目前先沉淀为可复制的规约，**不自动安装第三方 Skill、调用付费生成服务或改写工作台代码**。