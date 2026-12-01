# 潮汐观测岛 v3.0.1 · 修订交接

2026-12-01。基于 v3.0 的五站结构，修复步行镜头颠簸与资源等待体验。[在线访问](https://xuejh-tide-island.kevin-haooo.chatgpt.site) · [v3.0.1 固定发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v3.0.1)

- **工程** 标签对应提交 `dbfc2d8b6150dfe69ab2871a3be2c5308e2781d6`，原 v3.0 发布保留。[构建与验证](https://github.com/xuejh9-png/portfolio-island/blob/v3.0.1/tide-observatory/work/tide_model/STAGE.md)
- **附件** 离线网页 SHA-256 为 `33953ea86e1a062fef1369385d69bd4faa03e1b1b1222dfad4caf27c94c3d15d`。Blender 场景与 v3.0 一致，SHA-256 为 `19b0861108ec7a4524b9cef61160af92eba8fb6f8f56f9e6e81eed6bdc71b74a`。
- **托管** 继续维护同一个 ChatGPT Sites 项目 `appgprj_6b0eba3880888191b768201019def045`。
- **网络覆盖** 2026 年 12 月 1 日，北京移动独立 Chrome 浏览器直连返回 HTTP 403；覆盖北京、上海、广州、成都、武汉和三家运营商的 8 个自动 HTTP 探针也返回 403。访问受限时，由发送者直接提供离线 HTML，面试官可用 Chrome 打开。[HTTP 探针记录](https://api.globalping.io/v1/measurements/2GTqBh1cYmS16e4uj00021ba4)
- **验证** 离线网页已按仓库源码复打包并核对哈希。移动端 20 Mbps、50 ms 延迟的本次对照测试，冷启动至可行走由 8.20 秒降至 4.18 秒，热启动由 6.35 秒降至 0.68 秒，首次可行走前传输量由 17.78 MB 降至 8.13 MB。托管源码提交为 09191b1576c5fdb7bbe1db44dba1ce27bd7fe534。
- **线上回读** ChatGPT Sites 生产部署成功。公网 Chrome 实测冷启动及回访均可进入，回访时未再次请求主岛模型。
