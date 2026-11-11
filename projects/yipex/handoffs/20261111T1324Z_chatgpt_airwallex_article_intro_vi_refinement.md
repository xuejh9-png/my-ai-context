# YiPex · Airwallex / Alta 文章首段导语 UI 精修 · ChatGPT 交接

- 创建时间：2026-11-11 21:24（Asia/Shanghai，GitHub 写入约 13:24 UTC）
- 状态：**IMPLEMENTATION DRAFT / NOT BROWSER VERIFIED / NOT DEPLOYED**
- 当前共享上下文起点：`my-ai-context@4461e31d49696355a9e2021bbb2ceb701d877b38`
- 网站 main 起点：`yipex-website@0f38d36bf513486251e58433453db06da5e7f197`
- 本轮分支：`design/airwallex-lead-vi-aligned-20261111`
- 本轮网站分支 HEAD：`787df999faa171cb67fff56b5559a22ae6c0b7d7`
- 变更提交：`ca77f97700f41d163d76f9e2a3cf249c34beef30`（CSS）；`787df999faa171cb67fff56b5559a22ae6c0b7d7`（任务书）
- GitHub Draft PR：[xuejh9-png/yipex-website #17](https://github.com/xuejh9-png/yipex-website/pull/17)
- 执行任务书：[docs/tasks/20261111_airwallex_article_intro_typography.md](https://github.com/xuejh9-png/yipex-website/blob/design/airwallex-lead-vi-aligned-20261111/docs/tasks/20261111_airwallex_article_intro_typography.md)

## 发起原因与目标

负责人提供线上中文文章截图，明确 YiPex 网站总体视觉风格已经成立，要求替换开头难看的文字效果，但不得随意把全站字体换成另一套；中英双语都须一致处理，并要求在 GitHub 留下工程 Agent 无歧义可执行的需求。允许局部设计微调，不授权品牌重构或生产部署。

经查：
1. 真实问题是文章正文首段 `article.article-body > p.article-intro`；之前的“宋体导语”试排主要影响 Hero 副标题 `.article-standfirst`，命中错误。
2. 官网 VI 索引建议中文 PingFang SC / 英文 Inter；先前引入 27px 衬线导语、重复 @font-face 的试排已有负面反馈；不再按旧规格重复实现。
3. 线上现状来自用户截图与浏览器已打开页面；网站仓库 main 与生产部署 SHA 不得视为同一版本。此前手工试排的交接记录明确“未发 S3”。

## 本轮已实际完成

- 读取线上文章内容、代码 `src/pages.mjs` / `src/styles/v73.css` / 文章数据文件、VI 文档和 `docs/20261111_HANDOFF.md`。
- 从 main 创建独立分支，移除末尾上一轮已被否定的衬线大字规则/重复字体声明。
- 用只作用于 `[data-typography=editorial].article-body>p.article-intro` 的样式精修：中文 PingFang SC、英文 Inter、桌面 19px/500、移动 17.5px、深绿字色、左侧细绿色强调线；原文和其它 article selector 没有编辑。
- 编写明确任务书并创建 Draft PR #17，要求执行 Agent 继续真实浏览器 QA 和小范围调参、不得直接发布。
- 对 `main...branch` 做 GitHub 对比：ahead 2 / behind 0，仅 `src/styles/v73.css` 与 `docs/tasks/20261111_airwallex_article_intro_typography.md` 两项变更。
- 静态检查 CSS 左右花括号各 640 个，新版导语选择器与中英字体栈存在，旧 `@font-face` 重复定义已移除。

## 本轮未完成与风险（不得写 PASS）

- **未运行本地 `npm run build` / `npm run verify`**：GitHub 修改工具无法代替 Mac 本地项目执行。
- **未执行真实浏览器前后截图与计算后字体检查**：仅有结构和代码证据；视觉效果仍需负责人/ChatGPT 看图验收。
- **未合并 PR、未发布网站**；用户打开的线上 URL 仍是既有生产样式，不能声称已变更。
- GitHub main 可能与本机未提交的另一轮试排不一致。执行者需要先检查 `git status`、`git diff` 和远端分支，不能 `reset --hard` 覆盖其它 AI 已做的工作。

## 下一执行 Agent：必须做

打开 PR #17 / 任务书，先检查本机版本冲突 → 用真实浏览器比较 ZH/EN 1440、1024、768、414、390、375、360px → 如有必要只在导语范围微调 → 测实际 computed font、英文换行、引用编号、无横向溢出 → 执行项目已有 build/verify → 在 PR 上传可验收截图和真实测试日志 → 完成审查后再讨论合并和上线。不要新增 Agent、重做整站或伪造通过结果。

## 回滚

当前为隔离 feature branch，main 和 production 不受影响。弃用该设计只需关闭 PR #17，不要修改 main；若将来合并后需要回滚，使用该 merge commit 的常规 `git revert`，不得强推。
