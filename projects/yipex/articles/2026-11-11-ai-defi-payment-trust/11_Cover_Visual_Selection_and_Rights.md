# Stage 10–11｜正式封面选择与替换记录（2026-11-11）

- 关联文章：《AI 可以复制代码，却复制不了信任：稳定币支付的竞争壁垒是什么？》
- **负责人明确指定**：`https://unsplash.com/photos/laptop-displaying-ai-integration-logo-on-desk-qQrQcKqLhvs`；这是对前一张“玻璃建筑”封面的替换决定。
- 选用路径：**Search-before-Create / 实际摄影 / 非 AI 生成**。
- **当前状态**：`COVER_SELECTION_USER_APPROVED / SOURCE_LICENSE_VERIFIED / BINARY_NOT_STAGED / CROP_QA_PENDING / NOT_DEPLOYED`。
- **本文件为唯一现行封面依据**：旧建筑图不再是可使用候选。不能把选择批准等同于图片二进制或官网页面已完成。

## 01 现行唯一封面：AI Business

| 字段 | 已验证信息 |
| --- | --- |
| 原图标题 | *Laptop displaying ai integration logo on desk* |
| 摄影师 | Jo Lin（Unsplash @jolin974658） |
| 用户指定官方页面 | https://unsplash.com/photos/laptop-displaying-ai-integration-logo-on-desk-qQrQcKqLhvs |
| Unsplash 原图 CDN（页面 Image 链接） | https://images.unsplash.com/photo-1758626104169-6835c0bd03e3?auto=format&fit=crop&fm=jpg&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&ixlib=rb-4.1.0&q=60&w=3000 |
| 页面描述 | Person using a laptop to access AI-driven solutions |
| 原始发布日期 | 2025-09-23 |
| 图片页版权标注 | **Free to use under the Unsplash License / Download free**，并非 Unsplash+ |
| 官方许可 | https://unsplash.com/license |
| 署名建议 | Photo: Jo Lin / Unsplash |
| 使用场景 | YiPex 行业洞察的 AI × 商业 / 企业软件主题封面，中文和英文共享 |

**许可边界**：Unsplash License 允许免费下载、修改与商业使用；不强制署名（建议保留来源记录）。仍需避免把照片内的第三方标识、界面或人物表现成 YiPex 自有软件、客户证明或合作伙伴。照片只是编辑性封面。

## 02 图片内容与选择理由

- 照片中是一台桌面笔记本电脑，屏幕有 **“AI INTEGRATION”** 字样及非 YiPex 图形标记；旁边是桌面植物、手机、浅色桌面。总体偏深蓝 / 中性商业科技场景。
- 它能直接表达“AI 已进入商务软件工作流程”，比上一方案的玻璃建筑更符合负责人最新要求 **“AI 商业”**。
- 屏幕文字属于**摄影素材自身画面**，并不是 YiPex 产品截图、AI 已提供的公司功能或文章附加的产品承诺。中文和英文可以共享此图，但不能把嵌入英文误称为“无文字素材”。
- 不额外叠加模拟支付看板、假数据、别家公司 Logo，也不修改屏幕为所谓的 YiPex 实际产品界面。
- 因有屏幕图形标记，正式对外前仍应检查第三方商标/误导性背书风险；用户对图片本身的选择已明确，不再换回建筑图。

## 03 Visual Spec / Material Placement Map

| 属性 | 固定要求 |
| --- | --- |
| 媒介 | 官网文章 Hero、列表缩略图、OG 分享图 |
| 原图 | 仅使用上述 Unsplash 照片，**不得以 AI 生成图代替** |
| 语言 | ZH / EN 共用原摄影；图中自带“AI INTEGRATION”（英文），Alt 与文章标题分别本地化 |
| 页面裁切 | 建议 16:9，优先保留笔记本屏幕 AI INTEGRATION 及可辨认的商务桌面，不拉伸 |
| OG | 推荐 1200×630，真实裁切后检查桌面与屏幕是否在图内 |
| Mobile | 360 / 375 / 390 / 414px 重新核对取景；可用 4:3 或可读比例，绝不缩放文字来硬塞 |
| 官网视觉 | 尊重现有 YiPex 浅底 / 深绿字体与间距；不强行把照片调成不自然的品牌绿 |
| 正式资源建议 | `public/assets/articles/ai-code-trust-stablecoin-payment-moats/hero.webp`（最终路径服从官网项目现行资产约定） |
| ZH alt | “办公桌上的笔记本电脑显示 AI INTEGRATION 字样，表现 AI 在商业软件中的应用” |
| EN alt | “Laptop on an office desk displaying AI INTEGRATION, representing AI in business software” |
| 禁止 | 未经确认的 YiPex 产品 UI、虚构客户与银行合作暗示、擅自修改批准中文文章正文 |

## 04 真实验收状态

| 验证 | 结果 |
| --- | --- |
| 用户指定唯一封面 | **APPROVED**（当前对话明确给出 URL 与替换指令） |
| 官方来源页 / 图片身份 | **VERIFIED**（Jo Lin，标题、日期、下载入口） |
| 官方页面免费许可 | **VERIFIED**（Unsplash License） |
| 图片原始地址 | **FOUND**，已在页面 Image 链接中获取 |
| CDN 图片下载到可提交文件 | **FAILED**：当前网络容器无法解析 `images.unsplash.com`，下载工具亦失败 |
| 正式图片文件 GitHub blob / 文件 SHA | **NOT AVAILABLE / NOT UPLOADED** |
| 实际 16:9 / OG / mobile 裁切 | **NOT TESTED** |
| 网站源码中的 hero / og:image 替换 | **NOT IMPLEMENTED**（文章本身尚未进入网站工程） |
| 线上发布 | **NOT DEPLOYED** |

**严禁冒充生产素材已落地**：本轮 GitHub 替换的是选图权威记录与工程引用，不是静态图片上传；需要有本机网络与官网代码访问的实现者下载原始 JPG/WebP，核对分辨率、授权、裁切与真实文件 SHA 后，才可将状态升级为 `APPROVED_PRODUCTION_ASSET`。

## 05 被替换方案（仅作历史审计，不再作为备选）

- 曾选：Cai Fang，*Modern glass building reflecting dark shadows*。
- 旧地址：https://unsplash.com/photos/modern-glass-building-reflecting-dark-shadows-sq3xy_x0dcA
- **2026-11-11 已由负责人最新指定的 Jo Lin AI Integration 封面取代。** 旧图不得再用于本文 Hero、缩略图或 OG。
