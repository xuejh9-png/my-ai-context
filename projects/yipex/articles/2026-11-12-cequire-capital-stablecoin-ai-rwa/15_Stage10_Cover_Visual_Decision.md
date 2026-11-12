# Stage 10｜Cequire 文章视觉判断与正式封面来源选择

日期：2026-11-12。阶段状态：**VISUAL_NEED_ROUTING_PASS / HERO_SOURCE_SELECTED / RIGHTS_SOURCE_VERIFIED / BINARY_NOT_STAGED / VISUAL_QA_PENDING / NOT_DEPLOYED**。

## 一、Visual Need Gate
- **封面：需要**。本文讨论迪拜投资机构Cequire计划投入1亿美元，围绕稳定币支付、AI支付、RWA研究商业模式与利润归属。一张真实现代金融区摄影能给读者建立“金融资本与基础设施”阅读背景。
- **正文配图：不额外增加**。七节分析依靠已审核文章论证成立；本文没有必须绘制的批准业务流程或独立量化数据集。不制造虚假AI机器人、稳定币符号拼贴或未经核实的数据图。保持一张封面即可。
- 图片必须是**环境上下文而非证据**：不得表述为Cequire办公总部、YiPex办公室、真实客户、Visa/Circle/YiPex合作或具体投资项目。

## 二、实际网上选定的唯一封面
- **摄影作品**：*A view of a city from across the water*，Kate Trysh。
- **原始来源页面**：https://unsplash.com/photos/a-view-of-a-city-from-across-the-water-3Si_buQHhYs
- **页面原文说明**：Modern skyline in Financial district of Dubai downtown with unique skyscrapers under a cloudy sky and traffic bridge。
- **原页日期**：2024-09-17；摄影地：Dubai, United Arab Emirates。
- **Unsplash官方许可**：https://unsplash.com/license；原页显示“Free to use under the Unsplash License”；允许商用与改编裁切，不要求署名（建议保留来源记录）。
- **图像定位标识**：`https://images.unsplash.com/photo-1726533765275-a69cfd7f9897`，只能用来辅助找到原图，不允许以远程URL热链代替受控的本地生产文件。
- **选择理由**：与“迪拜资本/全球金融中心”主题贴合；真实摄影、不含编造金融产品、客户页面或交易数据；适合成熟B2B金融科技视觉语言。
- **权利边界**：Unsplash许可不自动涵盖照片中可能出现的其他商标、明显人物、独立著作权对象；工程执行者下载高清图后需实际检查，详见 `16_Cover_Source_License_Manifest.md`。

## 三、被冻结的视觉设计方向
1. 中文/英文共用一个**无字**主图 `assets/shared`；HTML展示不同语言标题，不将字烙在图片上。
2. Desktop Hero：16:9为优先，建议1920×1080等级清晰度，建筑和地平线完整；不能压扁/拉伸。
3. OG：独立1200×630裁切与实际预览；不得拿低清OG预览图作为正式文件。
4. Mobile：必须在360/375/390/414px真机宽度分别检查，必要时用同一原照片单独制作mobile变体。Reflow而非把桌面布局缩小。
5. 颜色按现有YiPex VI及文章模板，允许轻微曝光处理，不添加大面积赛博霓虹、加密货币图标、强渐变、假交易数据或公司品牌标志。
6. 封面只用于**文章顶部、文章列表卡片、OG/Twitter**；正文不额外插图。
7. Hero alt：中文“迪拜金融区城市天际线，现代高楼与城市道路”；英文“Modern high-rise buildings and roads in Dubai’s financial district”。

## 四、完成与未完成
- Visual Routing：**PASS**；Search-before-Create：**PASS**；平台的通用商用许可与该作品页面声明：**已核实**。
- 图像原始文件下载、原始尺寸、二进制SHA256、裁切、压缩、生产文件入库、真实视觉预览：**NOT RUN**。当前执行环境尝试访问远程图像CDN失败。
- **本文件选的是正式候选来源，不等于已通过 Stage 11 的 production-ready asset gate。** 工程Agent需做资源下载与实际视觉QA后才能升级状态。
