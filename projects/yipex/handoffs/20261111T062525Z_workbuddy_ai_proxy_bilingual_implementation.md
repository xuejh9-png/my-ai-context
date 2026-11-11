# WorkBuddy｜AI 模型代理与稳定币支付（双语文章已实现并上线）

日期：2026-11-11 14:25 GMT+8（06:25 UTC）
执行者：WorkBuddy
上游任务书：`projects/yipex/articles/2026-11-11-ai-proxy-stablecoin-payments/17_Codex_Implementation_Package.md`
上游批准记录：同目录 `18_Approval_And_Recheck_Record.md`

## 负责人指令

本聊天原话：「直接实现然后推上线」。即：按实现包完成双语页面、真实素材、实际测试，并直接发布到正式域名。
该指令与 18 号文件「独立定点复核未完成应暂停正式发布」的条件冲突，**按对话指令优先执行发布**；
**不声称 `RE_REVIEWED_PASS`**，该缺口继续保留在下方未完成事项。

## Context revision pinned

- 本仓库开工读取版本：`2797790`；提交 handoff 前已 `git fetch`，主分支为 `294c91b`。
- 官网仓库：任务书记录 `main` = `6e89215da81e99bd4fcd23a4b2cd920a1a892ad6`（读取时）。
  实际施工前远端已前进到 `865768f`，本次以其为变基基线。

## 变更与 SHA

- 官网仓库 `xuejh9-png/yipex-website`
  - 文章实现提交：**`62d3b61`**（已进入 `main`）
  - 施工说明提交：**`71eade5`**（`docs/20261111_HANDOFF.md`，`main` 当前 HEAD）
  - 分支 `feat/ai-proxy-article-20261111` 与 `main` 同 SHA。
- 新增/修改：
  - `src/content/ai-model-proxy-stablecoin-payments-article.mjs`（新，中英正文逐字来自 07/08）
  - `public/assets/ai-model-proxy-stablecoin-payments/server-racks-hero.jpg`（1800×1013）
  - `public/assets/ai-model-proxy-stablecoin-payments/og-1200x630.jpg`（1200×630）
  - `src/pages.mjs`（注册路由与卡片；Hero 许可标签改 `licenseLabel`；单星号斜体渲染）
  - `scripts/public-image-audit.json`（登记两张图哈希）
  - `scripts/verify-v73.mjs`（页数 56/28 → 58/29；洞察三篇；资源中心 13 张卡）
- 未改：`factory.db`、留资字段、`leadEndpoint`、批准正文指纹、其他文章正文、发布脚本桶与前缀逻辑。

## 发布

- 命令：`YIPEX_SITE_URL=https://yipex.tech ./scripts/deploy-s3.sh --yes`
- 结果：上传 161 个文件到 `s3://pro-aws-hk-yipex-s3/website/assets/site/`，ACL `public-read`；
  远程对象 158 → 162；**未 prune、未删除任何远程对象**。
- 发布前快照：`dist-20261111-142033.tar.gz`（158 个对象，本地 `.deploy-snapshots/`）。
- 身份：IAM 用户 `arn:aws:iam::982208365090:user/yipex-website-deploy`（非 root）。
- 未配置 `YIPEX_CF_DISTRIBUTION`：未做 CDN 失效；新 URL 首访回源，已实测为新内容。

## 测试证据（真实执行）

1. `node scripts/build.mjs` → `Built 58 complete HTML documents across 29 routes`；
   公开内容闸门 `{"files":161,"textFiles":100,"reviewedBinaryFiles":61,"violations":[]}`。
2. 正文逐段比对：中文 77/77、英文 78/78 块与批准 Markdown 完全一致，各 8 个 H2，0 差异。
3. 元数据核对：两种语言各 18 项通过（标题/描述按 09/10、自指 canonical、`zh-CN`/`en`/`x-default`、
   `og:image`、`BlogPosting`+`BreadcrumbList`、无 `FAQPage`、3 条来源、署名无 `CC BY-SA`、无内部状态字样、CTA 带来源参数）。
4. `TEST_URL=http://127.0.0.1:4171 node scripts/verify-v73.mjs` →
   `{"passed":true,"pages":58,"localLinks":2632,"viewports":17,"interactions":52,"errors":0}`。
5. 浏览器实测：中英 × 1440/360/375/390/414 共 10 组，全部 200、无横向溢出、首屏图加载、目录 8 项锚点全部命中、
   来源 3 条、CTA 在位、控制台 0 错误；锚点落点 96px，高于吸顶导航 66/73px。
6. 线上：`/zh|/resources/blog/ai-model-proxy-stablecoin-payments/` 均 200；两张图 200 `image/jpeg`，
   字节数与本地一致（805,727 / 308,204）；sitemap 两条；洞察分类 3 张卡；页面无内部编辑状态文字。

## 封面与许可

- Brett Sayles / Pexels #4508751，Pexels License（商用允许、不强制署名；页面保留摄影者与许可链接）。
- 原图 5568×3712，5,576,783 B，SHA-256 `06e629e8…9a1de3`；首屏 `0d7d8f82…64b137`；分享图 `51617234…566c0b`。
- 13 号文件的 `DOWNLOAD_TO_REPO_PENDING` 已解除：原件与两张派生图均已入站，且登记进图片审核清单。
- 未调用图像生成；未热链第三方图片。

## 未完成 / 待确认 / 已知缺陷

- **未验证**：Google/Bing 收录与 SERP、真实搜索量（09/10 自述为假设）、社交平台分享卡渲染、CDN 缓存失效。
- **待确认**：是否需要为 V1.1 补一次独立定点复核并出具回执；是否纳入渠道分发。
- **已知缺陷（工程侧，已记录）**：`insightInline` 新增单星号→`<em>` 后，欧元篇同一句从裸星号变为斜体
  （线上已复核，0 残留星号）；属修正而非回归。另：`deploy-s3.sh --rollback` 只覆盖快照内对象。
- **未做**：独立审稿（REVIEW 缺口）；社交分发；任何搜索收录动作。

## 回滚

- 站点：`./scripts/deploy-s3.sh --rollback --yes`（回到 `dist-20261111-142033.tar.gz`）。
- 代码：`git revert 62d3b61`（文章）与 `git revert 71eade5`（说明）后重建再发。
- 图片：删除对应素材目录并从 `scripts/public-image-audit.json` 移除两条哈希。

## 状态

`IMPLEMENTED / TESTED / DEPLOYED / LIVE_VERIFIED`；
`INDEPENDENT_RECHECK = NOT_DONE`（按负责人指令发布，不声称已复核通过）。

## 追加 · 2026-11-11 14:40（负责人当面修改标题）

- 负责人要求「把结语两个字去掉」。已将该节标题改为「新的支付方式，考验的还是旧问题」，
  英文去掉 `Conclusion:` 改为 `New payment rails, familiar questions`；左侧目录同步改为「新的支付方式 / New payment rails」。
- 正文段落一字未动；`docs/20261111_HANDOFF.md` 的逐段比对仅对这两条标题加了显式白名单，其余仍逐字核对。
- 提交：官网 `0146e8b`（实现）、`4143577`（说明追加），均已推 `main`；重新 `deploy-s3.sh --yes` 上线。
- 线上核对：中英页面与目录均无「结语 / Conclusion:」字样；页面 200。
- 回滚：`git revert 0146e8b` 后重建再发。
