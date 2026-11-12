# Stage 10–11｜视觉决策与素材来源 QA V2（2026-11-12）

- 文章：稳定币供应收缩与企业跨境付款，中文版 V1.1 已获负责人批准，英文完成本地化
- 任务：封面必须先搜索真实商用素材，做视觉与授权审查，再进入工程
- 当前状态：`SOURCE_VISUALLY_REVIEWED / LICENSE_VERIFIED / ORIGINAL_BINARY_NOT_STAGED / PRODUCTION_ASSET_GATE_BLOCKED`
- 不是“已正式批准生产图片”，因为图片原件尚未进入仓库，也没有通过站点内的实际裁切、浏览器与移动端QA

## 阅读目标 / Visual Need

文章讨论的是跨境贸易企业如何从稳定币收款进入兑换与目标货币付款，不是市场币价预测。推荐采用贸易港口的真实航拍照片，避免虚构产品 UI、K线、概念币或通道截图。封面是建立真实场景的唯一主视觉；现阶段不再额外制作装饰性机制图。

## 首选真实照片（本轮经过原始作品页与预览核对）

- **摄影师**：Tom Fisk
- **作品**：*Top-view Photography of Cargo Ship With Intermodal Containers*
- **Pexels ID**：`3057963`
- **照片原始页面**：https://www.pexels.com/photo/top-view-photography-of-cargo-ship-with-intermodal-containers-3057963/
- **Pexels 原始下载源**：https://images.pexels.com/photos/3057963/pexels-photo-3057963.jpeg?cs=srgb&dl=pexels-tomfisk-3057963.jpg&fm=jpg
- **授权说明**：https://www.pexels.com/license/
- **照片描述**：货轮、集装箱堆放与码头机械的高角度俯拍；画面上下有深色海水、红蓝集装箱与工业线条，直接匹配国际贸易主题
- **照片非产品事实**：此港口与画面中组织不被主张为YiPex服务国家、合作方、客户、清算通道或交易案例
- **预览QA（人工浏览器图片检查）**：主体清晰，色块分层明确，风格比此前选择的散乱港口仓库照片更集中；在当前可见缩略图下未发现突出的大号商标，但**不等于原尺寸细节的全面品牌风险检查**
- **许可QA**：Pexels 明确允许免费商业网站与博客使用、修改，署名非必需；明确禁止暗示画面中的人或品牌背书；不得把照片并入YiPex商标

## 旧候选保留作备选，不做静默覆盖

- Diego F. Parra / Pexels `24244234`：https://www.pexels.com/photo/aerial-view-of-containers-and-machinery-in-a-port-24244234/
- 切换原因：原图可辨识第三方航运品牌、画面货柜与吊机零散，作为专业金融科技首屏的视觉聚焦较弱。此素材仍有图库商用许可，但暂降级为`REFERENCE_ONLY`。
- 新闻数据来源图表：不使用 Glassnode 数据图像截图，因为本篇不需要额外图表，且未取得图像再利用许可。

## 视觉规格（已冻结意图，实际图片文件仍需工程QA）

- 作用：作为单张共享Hero/OG摄影封面，不是正文事实证据。
- 语言：`shared`，无任何烙印中文或英文文字；H1、摘要、正文都在可访问的网页文字层。
- 中文ALT：“俯拍集装箱货轮和港口装卸设施，展示国际贸易物流场景”
- 英文ALT：“Overhead view of a container ship and port cranes in an international trade setting”
- 构图：照片适配现有官网Blog Hero/OG的尺寸规范；建议按现有模板生成适当长宽比的裁切版本。不能凭空指定未经验证的尺寸或者把图片整体拉伸变形。
- 手机端：必须分别核对 360、375、390、414px 的中文/英文布局、主体不被过度裁切、文字不压图、图边界与相邻内容对齐。
- 色彩：沿用照片自然色彩及站点已有VI；不添加伪造YiPex工作台 UI、不对第三方码头植入Logo。
- 内容安全：图中如有不可避免的第三方公司商标，不能暗示背书，可通过重新裁切或换图解决，不能未经授权删除现实标志造成误导。
- 页面标识/署名：可在图片说明或来源明细保留“Photo: Tom Fisk / Pexels”，并注明不构成业务合作关系。
- 生产文件与归档：实际图片下载后按网站既有资源目录和命名规则存储；计算 SHA256、记录尺寸和字节数、截图对比中文英文首屏。

## 尚未通过的硬门槛

本执行环境无法从 Pexels 将图片原始二进制直接下载到当前容器，也不能据此声称“生产图已落 GitHub”。因此当前仅完成真实来源、许可与预览构图层面的审查。

必须由可联网的 Codex / WorkBuddy 在官网代码仓库中完成：下载原图 → 检查原尺寸/品牌→按既有Hero规范裁剪优化 → 落库 → 构建 → 双语桌面+360/375/390/414px手机QA → 回传文件SHA与截图。以上任何步骤缺证据，均保留`ASSET_QA_PENDING`且不得部署。
