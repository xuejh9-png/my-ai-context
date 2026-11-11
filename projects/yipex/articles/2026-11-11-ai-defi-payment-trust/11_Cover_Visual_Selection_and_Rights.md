# Stage 10–11｜封面素材搜索、授权与视觉映射

- 文章：《AI 可以复制代码，却复制不了信任：稳定币支付的竞争壁垒是什么？》
- 日期：2026-11-11
- 负责人当前要求：“批准然后记得找一个视觉当封面”
- 视觉路径：**Search-before-Create**；使用现成真实摄影，不用 AI 生成，不制作带未经核实金融标识的“技术资产”。
- **当前状态**：`HERO_SOURCE_SELECTED / SOURCE_LICENSE_CHECKED / ORIGINAL_BINARY_NOT_STAGED / CROP_QA_PENDING / NOT_DEPLOYED`。
- 明确：已经找到并选定**一张**满足主题的封面来源，但暂未通过全部 Approved Asset Gate。不能把源页面浏览成功写作本地生产图片文件已上传。

## 01 已选封面（唯一主方案）

| 字段 | 实际来源 |
| --- | --- |
| 原图标题 | *Modern glass building reflecting dark shadows* |
| 摄影师 | Cai Fang |
| 原始图片页 | https://unsplash.com/photos/modern-glass-building-reflecting-dark-shadows-sq3xy_x0dcA |
| 源图直达（检索时可访问） | https://images.unsplash.com/photo-1765888366685-c3071053f426?auto=format&fit=crop&fm=jpg&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&ixlib=rb-4.1.0&q=60&w=3000 |
| 摄影发布日期 | 2025-12-16 |
| 取景 | 新加坡现代玻璃建筑立面 |
| 图片页面许可标注 | **Free to use under the Unsplash License**，不是 Unsplash+ |
| 官方许可页 | https://unsplash.com/license |
| 许可核对 | 允许下载、修改与商业使用，不强制署名但建议署名。遵守不冒充品牌/客户合作、不非法使用他人商标肖像限制。 |
| 推荐署名 | Photo: Cai Fang / Unsplash（可在图像脚注或页面版权记录中展示） |

## 02 Reading Purpose / 选择依据

文章的核心对照是“AI 可较快复制的软件”与“需要长期积累的金融基础设施及信任”。真实玻璃幕墙的结构化网格、深青绿色明暗层次，提供具有秩序感、资本市场与基础设施联想的**中性编辑视觉**，与 YiPex 深墨绿 + 亮绿的 VI 有色彩关联，但**不表示该建筑是 YiPex 办公楼、客户、金融合作方或自有网络**。

**不选的素材类型**：
- 无可追溯许可的交易所截屏、竞品图和概念海报；
- 过度科技感的 AI 人像、机器人、硬币、锁头、抽象币种标记；
- 为了“更科技”而捏造金融系统 UI、客户数据或业务网络图；
- 需要额外付费授权的 Unsplash+ 或 Getty Images 素材。

## 03 冻结的封面视觉规格（供工程准确实现）

- 使用场景：YiPex 中文/英文文章共用封面、文章列表缩略图与社交分享图的基础摄影。
- 资产类型：**shared（图片无文字）**；ZH / EN 相同图片原素材，标题和 Alt 文案在 DOM 中分别本地化，不在原图片上烙字。
- 下载位置（生产阶段推荐）：`public/assets/articles/ai-code-trust-stablecoin-payment-moats/hero.jpg`，具体路径以网站既有资产命名规则为准。
- 主图比例：desktop 16:9，建议最终静态资源宽度 ≥1600 px；如 OG 独立导出，建议 1200×630。
- 原图是纵向摄影，必须**先实际裁切并检查构图**，不能通过浏览器强行拉伸；推荐中央深浅交界及连续玻璃网格可见、不要留下边缘突兀的裁切。最终 `object-fit: cover`、具体 `object-position` 基于真实导出检查后冻结。
- Mobile：为 360/375/390/414px 提供可读的 4:3 或合理比例封面，建议采用同一原素材不同裁切，不缩小桌面文字。此图没有必要使用文字覆盖。
- 颜色：以原图的青绿调与 YiPex 既有浅底 / 深绿页面构图结合，不私自叠加高强度滤镜；Logo 如需出现必须使用官方 SVG，不放到图片像素层中。
- 输出文件：优先从摄影页原始下载高分辨率素材并另存优化版 JPG/WebP；记录尺寸、压缩质量、文件哈希、来源页、许可页和处理动作。
- Accessibility：`alt zh`：“深青绿色现代玻璃建筑立面，规整网格与光影形成抽象的基础设施意象”；`alt en`：“Teal glass building facade with a geometric grid and contrasting light and shadow”。

## 04 权利与质量 Gate

| 检查 | 结果 |
| --- | --- |
| Search-before-Create 实际执行 | **PASS**：已实际搜索多张免费/付费来源图并选一张 |
| 来源页 / 作者 / 来源 URL | **PASS** |
| 图片页标识免费可商用 | **PASS**；官方 Unsplash License 已核对 |
| 不展示假业务 UI / 未确认覆盖能力 | **PASS**（所选照片为建筑抽象视觉） |
| 无内嵌中文/英文文字，跨语言可共享 | **PASS** |
| 原图文件实际下载、完整性 / 尺寸 | **PENDING**：当前环境图片 CDN 下载未成功 |
| 真实 16:9 裁切、清晰度、无水印检查 | **PENDING**：注意不要误用带 Unsplash 标记的 OG 缩略图 |
| Mobile 360–414px 实际图像适配 | **PENDING** |
| 前端与 SEO/OG 实际页面接入 | **NOT STARTED** |

**Gate 决定**：`SOURCE_SELECTED`，不是 `APPROVED_PRODUCTION_ASSET`。本轮不能说封面已部署。下一位可下载文件的执行者应从原图页拿到无水印原始图片，完成裁切 / QA，并记录输出哈希后升级为正式可实现资产。若源文件不可取得或构图裁切不合格，需要重新找授权来源，不能用 AI 生成图偷偷替代。

## 05 Material Placement Map

| Language route | Hero / Article thumbnail | OG | Alt |
| --- | --- | --- | --- |
| ZH（站点真实 `/zh/`） | `assets/shared/hero`，正式文件待落地 | 同源裁剪的 1200×630 image | ZH 专属 ALT 文案 |
| EN（站点真实 `/`） | 同一 `assets/shared/hero` | 同源裁剪的 1200×630 image | EN 专属 ALT 文案 |

无其他正文插图：本篇已经有完整的三壁垒解释，正文的机制对比用排版和小标题即可，不为凑图而新增风险流程图。
