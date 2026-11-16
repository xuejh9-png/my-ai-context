# YiPex｜X 新闻视觉策划 V1.6 追加交接 · 2026-11-16

## 任务与确认
负责人针对本轮 ChatGPT 生成的巴西稳定币监管新闻封面明确「效果还可以，我认为可以保留，上 github 吧，还有 skill 之类的都重点放到生图的规划内容上。更新我们的 X 发布战略」。
工作范围：保留风格样张及可追溯素材链接；将新闻封面策划及参考 Skill 的角色写入当前人工 X 战略；不改变官网/工作台源码、不安装第三方 Skill、不自动发布 X。

## Context revision pinned
本轮开工时通过 GitHub 连接器读取 `xuejh9-png/my-ai-context`，最新可见提交：
`603e53dff2c3d6187efcad5f4e068c7f56525816`。
实际回读 `AGENTS.md`、`SYNC_PROTOCOL.md`、`projects/yipex/PROJECT_CONTEXT.md`、`DECISIONS.md`、`CURRENT_STATUS.md`、X V1.5/V1.4、`brand/README.md`、品牌 VI 与视觉复用规范。
通过 GitHub 连接器远程操作，**无本机 git pull --ff-only、无 Mac 工作树检查**；仅本次连接器读到的 GitHub 版本已确认，不能宣称本地已同步。

## 真实写入 / 提交
1. 新增 `projects/yipex/YIPEX_X_NEWS_VISUAL_PLANNING_SKILL_SPEC_20261116_V1.0.md`：`c9f12889c52a64d18156864b4daa58d81bf51d73`。
2. 新增 `projects/yipex/brand/X_NEWS_COVER_REFERENCE_20261116.md`：`aa389c93862e3f4b1928f7e6003f5245aafc1a92`。
3. 新增 X 战略 V1.6 `projects/yipex/YIPEX_X_NEWS_LED_BUSINESS_EDITORIAL_20261116_V1.6.md`：`1ad7b3ecb4620e1e627b1b46e71493a6db6916c0`。
4. `projects/yipex/DECISIONS.md` 追加 **D-080**，保留 D-079/D-078 历史：`f50bff427d4658ea1dfd7003476349ec99c81736`。
5. `projects/yipex/CURRENT_STATUS.md` 将 V1.6 设为当前 X 人工运营执行入口：`ea9109f10157e7a8e2c49e27b4a598a7bc5fe737`。
6. `projects/yipex/brand/README.md` 增加参考素材与 Visual Planning 索引：`4fd8fcb473f288f6c6e7ed75b298f485d40548c6`。

## 图片资产证据与边界
- 原始图片来自本次对话 image generation：`a_polished_editorial_style_infographic_news_cove.png`，本地实测尺寸 `1672 × 941`、`2,082,892 bytes`，SHA256 `2633f64712ced8fa2d53bb19e88bcbf38aef39c902a9b9d1963950a5bea5f8fc`。
- Google Drive 上传动作实际返回 `success=true`，文件 ID `1eXWC3IBno3A_kZN2MxeUuPEBjF2SdnU8`，文件链接：https://drive.google.com/file/d/1eXWC3IBno3A_kZN2MxeUuPEBjF2SdnU8/view?usp=drivesdk 。后续通过 Drive 元数据回读到同名文件、`image/png`、`size=2082892`、`shared=false`。Google Drive 目前为私有，GitHub 中是引用链接和审查档案。
- **没有把 PNG 二进制写入 GitHub Git 树**。不可报告为「GitHub 已上传原图」。用户如要求 GitHub 原始二进制直接入库，需要具备可从本地提交二进制的 Agent/路径，且遵循普通 push、不得强推。
- 图片被认可的是风格，不是内容 QA。Tether 类符号、BRL→代币→放大镜→全球概念箭头和 AI 渲染的 YIPEX 字标均仍需在正式成稿前审查/修改。

## 保留与未触及
- 保留 V1.5 路由：单条新闻可选 Repost/Quote/无图原创/1–2图原创/不发，Owned 主帖 >50% 为发布结构约束；不以 KOL 评论为主线。
- D-066 授权人员人工 X 发布，D-070 工作台已批准官网文章两类英文 X 草稿逻辑及 D-074 官网 USDC-only 公开口径均不变。
- 未触及 `yipex-growth` / `yipex-website` 源码、Mac 文件、官网部署、CRM 或 X 账号；没有安装候选第三方 Skill，也没有购买服务/配置凭据。

## 验证、遗留与回滚
- 计划 GitHub 文件回读核对全部路径、V1.6 指针、D-080、品牌资产链接；GitHub 文件写入已收到具体 commit SHA。
- **TEST=NOT RUN（无源码变更）**，**CI=NOT RUN**，**X_PUBLISHED=NO**，**BUSINESS EFFECT=NOT VERIFIED**。
- 下一轮用于正式发 X 时：先核实该事件真实来源与相关币种，再按 Visual Planning 生成或修改图，使用官方 Logo；人工验收并获得真实 X URL 后记录效果。先做 5 张有不同信息拓扑的真实新闻样张，评估事实错误、返工和缩略图可读性；不要直接升级生产自动化。
- 撤销方式：如需取消本次 GitHub 规则，按上述 6 个提交及本 handoff 提交分别执行正常 Git revert；保留审计历史，禁止 `reset --hard` 或强推。原图片在 Google Drive 不受 Git revert 影响，若需要删除须另行明确授权并核对引用。
