# Stage 10–11｜视觉素材清单与许可证记录（Circle × Tazapay）

> 原则：Minimum Sufficient Visual / Search-before-Create。先以 1 张真实商务环境实拍做文章 Hero；不使用 AI 伪造收购截图、银行界面、收购完成图或业务网络覆盖图。

## 封面候选：PRIMARY SELECTED

| 字段 | 内容 |
|---|---|
| Asset ID | `hero-port-vancouver-2026` |
| 阅读目的 | 使读者直观联系跨境贸易、物流和本地支付执行环节；不用于证明 Circle/Tazapay 客户规模、网络、资产或合规事实 |
| 标题 | Aerial view of stacked shipping containers at a port |
| 摄影者 | Daniel Miksha |
| 原始摄影场景 | 加拿大温哥华港集装箱场航拍；Unsplash 标注日期 2026-01-23 |
| 原图页面 | https://unsplash.com/photos/aerial-view-of-stacked-shipping-containers-at-a-port-37mW7MvAOvU |
| 源图片（公开查看地址） | https://images.unsplash.com/photo-1769144256227-5185141c3aca?auto=format&fit=crop&fm=jpg&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&ixlib=rb-4.1.0&q=60&w=3000 |
| License | Unsplash License；https://unsplash.com/license |
| 对外使用权限 | 作品页面明确 `Free to use under the Unsplash License`；许可证允许商业用途、不强制署名（但建议署名）。不得误用画面中的可识别商标/人物作为授权背书 |
| 摄影者署名建议 | Photo by Daniel Miksha on Unsplash（可放文末素材来源、不可假装为公司自有图） |
| 版权状态 | `LICENSE_TEXT_CHECKED / SOURCE_PAGE_VERIFIED` |
| 视觉状态 | `SELECTED_SOURCE / DERIVATIVE_NOT_YET_DOWNLOADED / PRODUCTION_ASSET_NOT_APPROVED` |
| 技术下载 | 当前 ChatGPT 执行环境直接下载该链接失败（外部 DNS/网络受限）；只有源链接与搜索预览经过检查。不得把“选中素材”写成“已在官网本地 assets 生成图像” |

## 为什么选它

- 是现实贸易场景而非抽象发光数字货币图片；与全文“区块链之外，资金如何进入现实商业支付”一致。
- 图片无正文文字，属于 `shared` 素材，中文/英文同图；不需要分开绘制两份伪造英文图。
- 从公开预览看，航拍的集装箱、道路与操作设备有清晰结构，适合较克制的 B2B 金融科技视觉。真实显示前仍需核对清晰度、裁切及可读性。

## 视觉规格（给有站点素材写权限的执行 Agent）

- 从上述 **原始 Unsplash 页面**下载高清图，保存至现有网站资产目录，路径与命名遵守现有规范，例如建议文件名 `circle-tazapay-port-hero.webp`（**建议名，不是假定已存在文件**）。
- 制作站点使用的桌面 Hero variant（目标比例 **16:9**，建议宽度不低于 1600px），移动端允许单独裁切至 **3:2** 或按现有文章组件规则裁切；不压缩整张桌面图充当手机版。
- 优先保持中央港口作业区与集装箱的真实性；不得加入 Circle、Tazapay 或 YiPex Logo、数字标签、现金图、稳定币图标，避免错误背书。
- 不把照片描述成 Circle/Tazapay 办公室、客户、合作伙伴或支付通道。
- 中文 Alt：`从空中俯瞰港口集装箱场，展示跨境货物贸易的实际运营场景`
- English Alt：`Aerial view of a container terminal, illustrating real-world global trade operations`
- 若生产网页支持正文图与 Hero 的 lazy/fetchpriority 区分，按当前站点已有性能策略处理，避免新增高体积同步图片请求。
- 需要对桌面、360/375/390/414px 手机的显示实际检查主内容不被误裁，且图片不会造成横向溢出。

## Source / Rights QA

已核实：
1. 原始页面提供摄影者、地点背景与 `Free to use under the Unsplash License`。
2. 官方许可 https://unsplash.com/license 明确免费商业使用及一般署名政策。
3. 官网商用时不可把第三方图片的商标、人物或场景误称为公司合作或背书；如画面有可识别商标，发布前应再次审查裁切后的图片，必要时改用无商标的照片。

未核实：
1. 本轮未能在工作环境获取高清原始字节，因此没有完成最终尺寸、像素、压缩率、EXIF 与正式 crop 的生产 QA。
2. 未实测网站不同断点下的 Hero 裁切和加载质量。

## 视觉 Gate

**Visual Need & Routing：PASS** —— 封面有阅读目的，场景实拍优先。

**Rights Source QA：PASS（源页面及许可文本）** —— 仍需在实际落地时检查图内商标和正式裁切。

**Approved Asset / Spec Gate：SPEC READY, ASSET BLOCKED** —— 图片已选中，不等于最终优化文件已生成；执行 Agent 下载/转换/实际视觉 QA 后方可标记 `APPROVED` 并用于上线。
