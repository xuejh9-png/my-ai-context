# Stage 11｜封面许可与二进制资产登记（待工程补充实证）

## 版权来源
| 字段 | 值 |
| --- | --- |
| 作品 | A view of a city from across the water |
| 摄影师 | Kate Trysh |
| 照片源页面 | https://unsplash.com/photos/a-view-of-a-city-from-across-the-water-3Si_buQHhYs |
| 许可页面 | https://unsplash.com/license |
| 许可类型 | Unsplash 免费作品授权（原页注明 Free to use under the Unsplash License，非Unsplash+） |
| 使用限制 | 不原样转售照片；不建立竞争图库；照片中可识别人物/标志/作品有潜在独立第三方权利 |
| 官方限制说明 | https://help.unsplash.com/en/articles/2646379-what-if-there-s-a-brand-or-identifiable-person-depicted-in-an-image-that-i-download |
| 摄影师署名 | 建议资产台账保留 Kate Trysh / Unsplash；对外署名依法通常非强制 |
| 使用性质 | 新闻分析主题配图；**不是**Cequire/YiPex办公室、投资项目、合作伙伴或新闻现场 |
| 版权状态 | `SOURCE_LICENSE_VERIFIED`，但原始文件目检尚未完成 |

## 生产资产计划（路径在官网仓库内）
| 用途 | 文件（建议） | 完成条件 |
| --- | --- | --- |
| 受控源图 | `assets-src/cequire-100m-stablecoin-ai-rwa/kate-trysh-original.jpg` | 从原始作品页面下载高清图；实际SHA256、宽高与MIME必须回填 |
| Desktop文章顶部/卡片 | `public/assets/cequire-100m-stablecoin-ai-rwa/financial-district-hero.webp` | 16:9横裁、色彩与主体QA、清晰度达标 |
| 分享图OG | `public/assets/cequire-100m-stablecoin-ai-rwa/financial-district-og.jpg` | 1200×630、实际检查裁切与社交卡片效果 |
| Mobile（仅必要时） | `public/assets/cequire-100m-stablecoin-ai-rwa/financial-district-mobile.webp` | 360/375/390/414px无法正确显示Desktop主图时才生成；同一原始摄影 |

## 制作要求
- 先获取无水印原始文件，不要使用搜索引擎缩略图、Unsplash官方OG缩略图、Unsplash+变体，也不要热链外部图片作为生产资产。
- 可由现有照片流水线裁切/转WebP/JPG；不新装框架，不重构网页系统。
- 必须记录裁切、压缩参数及**真实**文件SHA256；查看原图内是否存在需要额外授权的人物或品牌标志，发现疑虑则标记 `RIGHTS_REVIEW_BLOCKED`。
- 不得使用假“Cequire大厦”“全球稳定币清算网络”的说明，不得把摄影图当作投资新闻的事实证据。
- 如实际原图比例不适合，暂停并交视觉负责人重新选图，不允许工程Agent在未记录情况下替换。

## 实际验证状态：空缺不能填PASS
- Downloaded original binary: `NO`
- Original dimensions / MIME / bytes: `NOT_VERIFIED`
- Original SHA256: `NOT_AVAILABLE`
- Production Hero dimensions / SHA256: `NOT_AVAILABLE`
- Production OG dimensions / SHA256: `NOT_AVAILABLE`
- Actual image rights inspection: `PENDING`
- Desktop / mobile image QA: `NOT_RUN`
- **Approved production asset:** `NO`，直至以上全部满足。
