# 视觉资产清单｜欧元稳定币 / Qivalis 文章

**状态：视觉方案与 SVG 文件已入 GitHub / 外部 Hero 仅选定来源，尚未导入二进制 / 最终发布批准与 Browser QA 待完成。**
设计基准：项目 D-076，以现有 yipex.tech 品牌浅纸白、深绿、亮绿、编辑式排版为参考；不再另造视觉品牌。

## 选中的资产（优先顺序）

| ID | 用途 | 文件或来源 | 版权/状态 | 语义要求 |
| --- | --- | --- | --- | --- |
| HERO-01 | 文章首屏的欧洲金融行业氛围 | [Frankfurt am Main, Central business district (2024).jpg](https://commons.wikimedia.org/wiki/File:Frankfurt_am_Main,_Central_business_district_(2024).jpg) | **CC BY-SA 4.0**，作者 Dr. Thomas Liptak；**SELECTED / NOT_IMPORTED**。需按下方要求处理署名，未将 JPEG 二进制入本仓库 | 真实法兰克福金融区场景，不代表 Qivalis/任何银行与YiPex有合作，不表示地点为发行主体总部 |
| DATA-01-ZH-D | 首节两个媒体统计快照对照，desktop | [assets/zh/euro_stablecoin_snapshots_desktop.svg](./assets/zh/euro_stablecoin_snapshots_desktop.svg) | 本轮原创、已入库 / CONTENT_CHECKED / VISUAL_RENDER_QA_PENDING | €751m/83% 与 ~€798.7m/79%，不把两快照当成可比时间序列 |
| DATA-01-ZH-M | 同上，mobile 竖版 | [assets/zh/euro_stablecoin_snapshots_mobile.svg](./assets/zh/euro_stablecoin_snapshots_mobile.svg) | 本轮原创、已入库 / MOBILE_RENDER_QA_PENDING | 不硬缩桌面图 |
| DATA-01-EN-D | English desktop | [assets/en/euro_stablecoin_snapshots_desktop.svg](./assets/en/euro_stablecoin_snapshots_desktop.svg) | 本轮原创、已入库 / CONTENT_CHECKED / VISUAL_RENDER_QA_PENDING | 英文标签独立排版 |
| DATA-01-EN-M | English mobile | [assets/en/euro_stablecoin_snapshots_mobile.svg](./assets/en/euro_stablecoin_snapshots_mobile.svg) | 本轮原创、已入库 / MOBILE_RENDER_QA_PENDING | 竖屏单列 |

## 为什么选择这组
- Hero：提供真实欧洲金融行业场景，而非生成虚假的银行合作机构、支付UI或伪真实交易场景。
- 数据图：解释最容易误读的“媒体供应量快照差异 ≠ 企业付款增长”。有明确阅读目的；无需再额外做复杂流程图。
- 不采用：Qivalis/银行未经许可的Logo拼贴、新闻媒体截图、未经许可的视觉源图、假钱包交易界面、无数据来源的全球支付网络地图。

## 审核与限制
- 数据来源：PANews 2026-11-10 与 Crypto Briefing 2026-11-09；媒体报告的具体统计口径不同，图只并排展示，不暗示计量统一/增幅。
- 图中的 €751M、€798.7M、83%、79% 只属于媒体报道的快照。
- 所有 SVG 文本、尺寸、语义色彩、证据来源在代码层存在；**尚未在真实浏览器按 desktop/360/375/390/414px × ZH/EN 渲染验收**。工程接手需实际截图并修错位，不能宣称已经 APPROVED。
- SVG 为内容衍生资产，不含敏感客户数据、伪造产品界面、USDT/Tether/泰达及未确认公司业务能力。
- 图中不放官方品牌Logo，必要时工程引用原官网SVG，禁止重绘。

## 摄影的署名与再分发条件
HERO-01 来源页面许可明确为 CC BY-SA 4.0。拟展示处或文章图注需保留：
“Photo: Dr. Thomas Liptak / Wikimedia Commons, CC BY-SA 4.0”及原始文件页、[许可全文](https://creativecommons.org/licenses/by-sa/4.0/)链接；如裁切或调色需标明“cropped/edited”。其ShareAlike条件要求被改编部分以相同或兼容许可分发。**不要把 Wikimedia 页面预览或任何第三方新闻站重传图误当成无署名商用授权。**

正式使用时由有本机/部署环境的执行方从 Commons 原图链接获取所需分辨率，检查图像真实性与Exif、裁切、授权和尺寸，并存进官网 repo 的受控媒体目录、记录文件hash与实际文件名。**这一步未完成之前不要将 HERO-01 标为已入库或在页面中引用外链图作为最终资产。**
