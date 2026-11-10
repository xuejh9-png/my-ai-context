# Addendum｜加拿大稳定币监管文章封面选材纠偏（2026-11-10）

## 本轮新指令

负责人指出：不能把「正文不加图」解释成「不由 AI 选择封面」；内容 AI 应主动挑选适合发布的正式摄影封面。

## 实际改动

- `projects/yipex/articles/2026-11-10-canada-stablecoin-safety/13_Cover_Asset_Manifest.md`：正式选定 Unsplash 摄影作品 `VviFtDJakYk`（Matthew Henry，Toronto Financial District）；记录原始链接、摄影作者、官方商用许可、构图目的、语言 alt、裁切目标、禁用/免责声明和素材 Gate。
- 更新 `11_Visual_Routing_Decision.md`：由「整篇不加图」调整为**一张正式摄影封面 + 正文不为装饰添图**。
- 更新 `12_Engineering_Handoff.md`：工程端负责下载真实图、裁切、授权与成品质量复核、ZH/EN shared 资源、Hero/卡片/OG 映射。
- 更新 `09_SEO_GEO_ZH.md`、`10_SEO_GEO_EN.md`：两版 OG 素材映射。
- 更新文章目录 `README.md`：新正式素材清单入口。

## 验证与边界

通过 GitHub connector 重读以上 6 份文件；均存在，SEO 两语包含 OG 指令、任务书不再出现「无新增正式图片」，来源链接已写入。版权依据为摄影原页 `https://unsplash.com/photos/low-angle-photography-of-building-VviFtDJakYk` 与 `https://unsplash.com/license`。未强推、未改官网源码。

- 未将图片实际下载到源代码仓库：`NOT_DOWNLOADED`。
- 未验证原始像素/实际页面裁切/移动端成品：`VISUAL_QA_NOT_RUN`。
- 网站源码改动 SHA：`N/A`；网站构建测试：`NOT_RUN`；生产部署：`NOT_DEPLOYED`；线上 SHA：`UNKNOWN`。
- 独立法律/合规审查仍未确认，不能以封面确定为依据发布正文。

下一位执行 Agent 先读新版 13/11/12/09/10/README 再落地摄影资产，并在网站真实预览中检查封面，写具体资产路径和版本 SHA。

回滚：如不采用该封面，仅普通提交更正 manifest 和相关引用，不强制推送、不覆盖已批准正文。
