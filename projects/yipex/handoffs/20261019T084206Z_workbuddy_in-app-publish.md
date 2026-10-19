# Handoff 20261019T084206Z_workbuddy_in-app-publish

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T08:42:06+00:00
- Status: **VERIFIED（代码/预览/回滚）**；正式发布 **尚未成功完成，等待负责人重新在 App 内确认**
- Context: `my-ai-context` `a3a99e5`
- Source: `yipex-v7.3` @ `949d2e5` + 未提交工作副本（文章实现 + 发布脚本修正）

## What was added

### App 内发布（负责人确认）
- 详情页第 9 步新增「发布到 yipex.tech」按钮；点击先弹出应用内确认框，列出：
  上传中英文页面与素材、先保存线上旧版快照、发布后核验并打开页面、不删除共用目录其它文件。
- 必须勾选「我已确认发布范围」才能点「确认发布」。
- 后端 `POST /api/jobs/<id>/publish` 要求 `confirm='yipex.tech'`；
  未通过自动技术检查（`auto_technical_qa`）一律拒绝。
- 发布在后台线程执行；界面每秒刷新状态；成功后 `FINAL` + 显示中英文线上链接；
  失败保持 `WEBSITE_QA` 并显示原因，**绝不把本地完成当已发布**。
- 启动恢复：`publish.status='running'` 在应用重启后标记为中断，要求重新确认，不补成功。

### 发布脚本修正（`yipex-v7.3/scripts/deploy-s3.sh`）
- **快照真实性**：第 4 步不再 tar 构建后的本地 `dist`；改为发布前从线上 S3 下载真实旧版对象，
  记录每个对象的 VersionId（`versions.tsv`），manifest `source=remote-s3`。
- **回滚不误删**：`--rollback` 去掉 `--delete`，只覆盖快照内对象；`website/` 是公司共用前缀，
  不能删别人的文件与安装包。
- **App 环境 node 兜底**：双击启动 PATH 不含 WorkBuddy 的 node 目录；
  脚本会从 `~/.workbuddy/binaries/node/versions/*/bin` 找 node，避免 `node: command not found`。
- 预览实测：123 个上传、线上 305 个文件、快照 297 个对象（排除 apk/zip/dmg），不上传。

## Incident（必须记录）

- 2026-10-19 16:31，负责人在 App 内点了发布；与此同时我在修改 `deploy-s3.sh`。
  Bash 正在执行的脚本被我改写，导致第 6 步上传图片后执行到一行注释时报
  `生效的折中。: command not found`，进程中断。
- 结果：部分图片已上传，**HTML 页面没有上传，新文章中英文 URL 仍 404**；
  没有标记已发布。
- 处理：用本次发布前从线上下载的快照 `dist-20261019-163253.tar.gz`（297 对象）
  执行 `--rollback --yes`，线上恢复到发布前状态；首页/中文站 200，新文章 404 已复核。
- 教训：**发布运行期间绝不能再改发布脚本**；脚本/代码修改必须先完成，再让负责人点确认。
  现在脚本已定稿，未在运行中被修改。

## Evidence

- `GET /api/dashboard`：`WEBSITE_QA / 待授权发布 / next_action=publish`；
  `publish.status=failed`，错误「发布过程中应用被重启，进程中断」；可重新点击。
- UI 验证：发布按钮存在；点击后应用内弹窗打开、勾选框存在；**未发送 POST**；无 JS 错误。
- 错误确认：`POST .../publish {"confirm":"yes"}` → 400「需要明确确认 yipex.tech」。
- 发布预览：`123` 上传 / `305` 线上 / `297` 快照；`source=remote-s3`；`remote_before=305`。
- 回滚：`--rollback --yes` 退出码 0；线上首页/中文站 200，新文章 404。
- 测试：
  - `test_publish` 7 项：确认拦截、成功才 FINAL、失败不进 FINAL、线上 hash/FAQ 核验、启动恢复；
  - `test_web + test_publish + test_workbuddy_unified + test_v15_gates` 共 77 项全过；
  - 之前 148 项关键集 + 34 项实现 + 34 项 CLI/停止仍有效。

## Remaining

- **未完成**：一次成功的正式发布 + 线上 URL/正文/FAQ/hash 证明 + 自动打开。
  需要负责人重新在 App 内点击确认（他明确要求本人确认，不代点）。
- 发布成功后应记录：`published_at`、`live_urls`、`deployed_source_sha`（949d2e5，`source_dirty=true`）、
  `build_hashes`、`live_checks`、`deploy_log`、回滚快照。
- `deploy-s3.sh` 仍无自动测试；只有预览/回滚实测。若要 CI，需 fake aws。
- 文章实现仍未提交（`src/pages.mjs`、`src/content/stablecoin-payin-risk-review-article.mjs` 等），
  发布后 `deployed_source_sha` 会标 `source_dirty=true`；是否提交由负责人定。

## Next

1. 负责人在 App 内点「发布到 yipex.tech」→ 勾选 → 确认；期间不要关闭应用。
2. 成功后核对中英文线上 URL、FAQ、页面 hash、发布时间；失败则看 `publish/deploy.log`，
   不重复点击（界面会禁止 running 状态）。
3. 若再次中断：启动恢复会把 running 标为 failed；先确认线上状态，再决定重试或回滚。
