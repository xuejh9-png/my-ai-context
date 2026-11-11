# Stage 10｜视觉必要性与路由（2026-11-11）

## 决策：一张真实摄影封面；正文暂不新增图

负责人明确要求“至少找一张素材做封面、一起放到实现包；不是生成图片”。执行 **Search before Create**：已经选定 Pexels 摄影，不调用图像生成模型。

## 阅读任务

- 文章主题跨越 AI 计算服务、代理 API 和稳定币支付。封面采用**真实数据中心机柜摄影**，用以表达“数字服务底层基础设施”，而不是夸大实拍主体与 Chainalysis 的关系。
- 无确凿案例截图/数据图可证明 AI 代理的真实付款路径；把示意图做成写实产品界面容易制造未经确认的事实。因此正文不强制配图，优先依靠现有段落与标题。
- 本文不画“某 AI 代理 → 某钱包 → 某交易所”的伪事实资金流；如果未来要增图，必须先冻结事实与图解规格，再单独审查。

## 视觉执行规格

- 原始选定素材：Brett Sayles, 2020, Pexels photo #4508751，真实数据中心过道、机柜设备；**非 AI 生成**。详见 `13_Cover_Asset_Manifest.md`。
- 用于中文/英文同一视觉：Hero、Insights 列表卡和 OG image，不叠加语言文字，不使用币种 Logo / AI 模型 Logo。
- 采用官网 VI：暖白主阅读背景 #FAFCF8，Brand Night #0D2119，Action #357E22，亮绿 #8FD629 只用于大色块/装饰；**不因为照片是深色就整篇改版**。
- 宽版 16:9 近似裁切，建议目标不低于 1600×900，保持真实摄影比例；图像不得拉伸。Hero 可配轻微遮罩提升前景文字对比，但不在照片上覆盖事实性图示。
- 同一照片用于两种语言，图片自身没有文字，适合 `assets/shared/`；手机端设置 `object-position`，确保主体不被错误裁切。
- 权利限制：Pexels License 允许网页商业用途；不得暗示摄影者/画面中的机构为 YiPex 或报道涉及主体背书。
- 不添加装饰币、AI 机器人、网络连线、虚构仪表盘或虚构品牌 Logo。

## Gate 状态

- SOURCE FOUND / LICENSE CHECKED / DESIGN DIRECTION APPROVED BY USER.
- **BINARY ASSET NOT YET STORED IN GITHUB**：当前 ChatGPT 工作环境无法把第三方源文件实际下载并写入 GitHub 的二进制资产目录，Implementation Agent 的首步必须通过下列核实的原图直链下载、验证 MIME/尺寸并把字节存入站点 `public/assets/<slug>/`。**不允许拿远程热链作为生产资源**。
- 该步骤尚未完成，不得标记 Asset Pack = binary-complete，也不得假称已通过 Browser QA。