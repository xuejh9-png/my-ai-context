# YiPex｜SoFiUSD × Polygon｜视觉资产选择与版本映射

日期 2026-11-16。正式发布前必须按官网真实资源路径和所选视口做最终 QA。本包**只冻结素材与视觉规格；不伪称已在站点渲染或部署**。

## 封面：重新选择一张此前未使用的实拍（禁止复用旧素材）
- **唯一选定新摄影**：Rafael Rodrigues，Pexels #36652829，《Cargo Containers at Busy Shipping Port》。
- **原始页面**：<https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/>。Pexels 页面记载 6240×4160，3:2，拍摄于阿根廷布宜诺斯艾利斯，2026-03-20 发布。
- **权属依据**：<https://www.pexels.com/license/> 可商用，保留商标和不暗示代言的限制。
- **排重证据**：在 YiPex 官网、增长、上下文三个 GitHub 仓库按图片编号和摄影师检索未发现使用记录；这只代表当前仓库可检索范围，不能取代真实原图哈希、历史封面和本地工作区比对。
- **硬禁止**：不可使用原方案 RDNE #8783533，或现有 `public/assets/website-refresh/industries/import-export/{desktop,mobile}.jpg`、`public/assets/container-port.jpg`、任何已经发布/使用过的照片；换文件名、滤镜、裁切不构成新素材。
- **当前状态**：`SOURCE_SELECTED / LICENSE_CHECKED / ORIGINAL_IMAGE_NOT_DOWNLOADED / IMAGE_DEDUP_QA_PENDING / CROP_QA_PENDING`。目前只有新的原始来源和版权记录，没有实际图片文件。
- **工程下一步**：从 Pexels 原始页面取得图像，记录原始 SHA-256、分辨率、来源和摄影师；与站内既有图库按原图/相似度排重；输出桌面 Hero、移动端和 1200×630 OG；检查品牌标志、裁切清晰度与中英页面适配。
- **失败策略**：下载不到或发现原图曾被使用，则更换另一张具有明确许可、并通过同等去重检查的新照片；绝不回退旧素材。摄影照片不表示照片中的货运企业或 SoFi/Polygon/Mastercard 与 YiPex 合作。

## 正文唯一新增机制图：五阶段业务付款（自绘）
- 中文桌面 SVG：`assets/zh/workflow_zh_desktop.svg`（1200×330）
- 中文手机 SVG：`assets/zh/workflow_zh_mobile.svg`（390×835）
- 英文桌面 SVG：`assets/en/workflow_en_desktop.svg`（1200×330）
- 英文手机 SVG：`assets/en/workflow_en_mobile.svg`（390×835）
- 设计依据：2026-11-16 批准中文正文 V1.1 的第二章；五个阶段与文字事实完全一致。
- 视觉语言：官网暖白、深墨绿、淡绿表面与连接箭头；不使用伪造银行/钱包界面。
- 使用位置：第二章三问之后、五环节展开之前。每个语言与桌面/移动端应明确映射；`picture`/source media 或对应组件选择，不能简单等比例缩小桌面图。
- SVG 出图控制：UTF-8、无外链、无脚本、无埋入图片；无大规模隐含事实。
- 当前状态：`STATIC_RENDERED / LANGUAGE_VARIANTS_PRESENT / BROWSER_IMPLEMENTATION_QA_PENDING`。桌面中文与手机英文已本地渲染人工目视；其它组合仍需浏览器验收。

## 不使用的素材
- Polygon 或 SoFi Logo/官网新闻图：仅作事件研究引用，不作为 YiPex 主视觉，避免构成业务合作背书或混淆图片授权。
- 旧 Deck 含其他币种的流程图：与现行 D-074 对外口径可能冲突，不在本文启用。
- 未核实版权的财经媒体缩略图：不使用。
- AI 装饰性币、钱包、世界地图：没有新增信息价值，不生成。