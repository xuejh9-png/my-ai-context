# YiPex · X 视觉品牌硬门槛与巴西封面撤销 · 2026-11-16

## 任务与负责人授权
本轮明示：凡 YiPex 品牌元素参与 AI 生图必须严格遵守现行 VI；完整 Logo 与 Y 图标和官方原件一致；修改相关 GitHub 文件、删除先前巴西图片。当前明确指示覆盖同日 D-080 中保存该图的旧安排，不改变 X 内容策略与工作台流程。

## 证据与完成范围
- 上下文 GitHub 原始 HEAD：`b943d0836431e57ef2e3f5b14177ac9c3fddf765`。
- `my-ai-context` 规则/素材修改提交：`9551a412413674137405ddba2dfdb6c81b9b3ead`（5 个文件更新，2 个文件删除）。
- `yipex-website` VI 工程说明更新：`d0052a852a8e03231ad8a33838dd4412e6577c62`。只改 `docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md`，**没有改官网代码、没有构建或部署**。
- 已删除 GitHub 当前分支中的 `projects/yipex/brand/assets/20261116_brazil_stablecoin_cover_STYLE_REFERENCE_ONLY.svg` 与 `projects/yipex/brand/X_NEWS_COVER_REFERENCE_20261116.md`。
- 已将 Google Drive 中准确匹配的原 PNG `YiPex_X_Brazil_Stablecoin_Editorial_20261116_STYLE_REFERENCE_ONLY.png`（ID `1eXWC3IBno3A_kZN2MxeUuPEBjF2SdnU8`，2,082,892 字节）**永久删除**：连接器返回 `success=true`。

## 远端只读复验
- GitHub 当前树查询：上述 SVG 和参考页均不存在。
- 上下文仓库 5 个更新文件逐一回读：全部出现 `BRAND_QA_BLOCKED` 门槛；均无已删除图片文件/参考页的链接残留。
- 官网工程 VI 文件回读：确认有 `BRAND_QA_BLOCKED` 门槛。
- Drive 删除后读取同一文件 ID 返回 HTTP 404。
- 以上是**文件/规则静态验收**，不是现场生成图、浏览器 QA、工作台测试或实际 X 发布验证；本轮没有运行测试或发布。

## 约束与风险
- VI 规定：浅底绿 Y + 深色字标、深底全白官方字标；小型 Y 采用官方源资产或经批准渠道头像；安全空间/尺寸/颜色/字体见规范。
- 删除 GitHub 默认分支中的素材**不是清除旧 Git 历史**；历史对象可能可追溯，不进行强推或历史重写。Drive 已永久删除，无法按普通 Drive 回收站流程恢复。
- 本轮仅针对已定位的具体巴西 PNG/SVG，不代表全仓所有图片、第三方云备份或历史构建产物已彻底清理。
- 新增门槛仍为文档/人工运行规则，**未编码进生图工具或工作台自动阻断**。必须由实际视觉产出和后期合成流程验证。

## 接手与回滚
- 新增决策 D-081，明确覆盖 D-080 样张保留部分，其余 X 策略照旧。
- 若需修改规则，在保留历史审计前提下提交新的校正决定；对 GitHub 已推送改动用普通反向提交/选择性恢复，不强推，不因整体回滚重新恢复已被明确删除的图像。
- 如需对生成图实现自动 VI 校验，应另行基于实际生图样本、资产源、失败分类及误报率设计并验证，不因本轮文档更新声称已经具备自动化品牌 QA。
