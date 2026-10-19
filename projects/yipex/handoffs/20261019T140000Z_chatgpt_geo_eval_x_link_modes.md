# YiPex Growth · GEO 半自动验证 + X 两种链接位置交接

- 日期：2026-10-19
- 任务来源：当前 YiPex 聊天，负责人明确要求“直接实现，包括这次半自动、上传 GitHub”。
- 上下文锚点：`my-ai-context` 2026-10-19 已读 `SYNC_PROTOCOL.md`（开始前读取过该文件；此执行环境未获取其完整 checkout SHA，故 **Context revision pinned: UNKNOWN**，不可伪填）。
- 工程仓库：`xuejh9-png/yipex-growth`，默认主分支 `main`。
- 开工基线 SHA：`33f577fb3a268d3d4512914279cba6223d13ac79`。
- 功能分支：`feat/geo-manual-eval-x-link-modes-20261019`
- 最终已提交 SHA：`8aea4d4366a89e9a5389c68e344bb0e8567d0f1b`。
- 代码 PR：https://github.com/xuejh9-png/yipex-growth/pull/4 （DRAFT，未合并）。
- 现有功能讨论：https://github.com/xuejh9-png/yipex-growth/issues/3 ；不覆盖其他已开 P0 Issue #1。

## 做了什么
1. `yipex_factory/geo_eval.py`：8 条固定问题/6 个平台入口，粘贴回答和来源的结构化校验，未测试 / 未检索 / 有效回答 / 失败严格区分；`yipex.tech` 引用只在用户明确提交 URL 并核对时算有效。
2. `prompts/channel_x.md` 从 v0.4.1 升至 v0.4.2：在保留事实校验的前提下优先生成简短、有具体业务价值的导流短帖，不强迫把全篇机制塞入一帖。
3. `yipex_factory/web_ui_geo.py`：在同一 Growth 本地服务的 `/geo-eval` 页面实现问题复制、平台打开、回答/来源导入、历史对比；无新增 API、无定时自动搜索。
4. `web.py`：复用已有 Growth 数据底座，新增 `/api/geo-eval/questions`、`/api/geo-eval/report`、`/api/geo-eval/import`。
5. X 分发扩展：`inline` 主帖直链或 `first_reply` 首评放原文，后者使用独立 `utm_content`，必须人工确认主帖+首评两个真实 URL；沿用零付费 X API 的 Web Intent。
6. 新增 GEO 单测与 X 模式单测；`docs/GEO-EVAL-X-LINK-MODES.md` 给出完整操作和回归清单。

## 验证（严格证据分级）
- VERIFIED：连接 GitHub 读取指定 feature branch，9 个改动文件都存在；GitHub compare `ahead=17, behind=0`（取得报告时）。
- NOT VERIFIED：Python `unittest` 尚未运行；本会话无法获取用户 Mac 运行环境，不得声称 WKWebView、浏览器点击和真 X 发布已通过。
- NOT DEPLOYED：`main` 未合并、Mac App 未打包、官网未变更。
- 建议回归：
  `python3 -m unittest tests.test_geo_eval -v`
  `python3 -m unittest tests.test_distribution -v`
  `python3 -m unittest discover -s tests -v`
  再进入本机 `/geo-eval` 实点一次有效/错误/未联网样本及历史比对；X 用测试帖子验证直链和首评双 URL。
- 不做从 GH 最新 SHA 推断本机工作区或生产部署 SHA 的行为。

## 风险 / 后续
- A. 测试可能暴露兼容性问题：优先修复新分支，不允许越过原有质量/发布 Gate。
- B. 首评与主帖关系在不调用 X API 情况下只能由操作者核对，非平台回执。
- C. 消费者 AI 网页结果与 API 结果不同；实验不使用收费 API，不能称全自动或覆盖所有访客。
- D. X 格式点击归因可按 UTM 细分，但其他转化指标仍取决于现有真实流量和 CRM 数据。

## 下一步与回滚
由本地 WorkBuddy 拉取功能分支，先检查本机是否有未提交改动，隔离工作树执行上述测试；报告具体失败 ID、Mac App 包和 UAT。只有验收通过并经负责人批准后才合并与重打包。

尚未合并时回滚＝不合并 PR / 删除功能分支即可，不影响 `main`。合并后正常 `git revert <merge-sha>`，不得强推。
