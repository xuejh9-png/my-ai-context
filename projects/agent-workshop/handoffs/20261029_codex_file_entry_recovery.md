# 本地文件入口恢复｜2026-10-29

- Context revision pinned：`3e2f1710a0cd060a8f8ce1375209567da61c1225`，开工 `git pull --ff-only` 已是最新。
- 源码 `xuejh9-png/agent-workshop-cn` / `opus-v12-handoff`：修改前 `711b53c1a1efef4b79c2647ec86ff45aaa6ad481`，被测实现 `5a9efef748b0240f79c82558d44d1196eb0e5777`，推送含证据HEAD `ac2a30c35bd22c51c59c4710d0027a2a1dc35a26`。
- 用户从 `file:///.../index.html` 打开工作台，初始化和新建项目均报 `Failed to fetch`；8891服务实查正常。前端 `boot()` 现在先把file协议转到 `http://127.0.0.1:8891/`，不从文件页面请求API，README明确打开方式。未改跨域、权限、数据库或字号。
- 实跑 `node --check app.js`（0）、`node --test tests/frontend.test.cjs`（13 pass，0 fail/skip）、`git diff --check`（0）。测试执行实际启动函数，file分支无API请求。浏览器用原有临时fixture新建项目、保存、刷新保留成功，截图只含合成数据；临时进程/标签已清理。8891真实入口重新加载成功，无错误，body14px、输入框14.5px。
- 上轮diff仅改变侧栏字号，全局及聊天输入字号未改；原文件页是否额外缩放尚未确认，未用CSS补偿。浏览器工具不允许直接访问file协议，file跳转分支由确定性测试验证。此轮未跑Python后端测试或真实模型（无后端变化）。证据：源码 `evidence/v12/file-entry-20261029/REPORT.md`。
- 状态：ROUTINE / REVIEW_OPTIONAL，无另派独审；工程修复VERIFIED，显示效果待负责人确认。CI NOT VERIFIED，NOT_DEPLOYED，原G5与WorkBuddy文件限制不变。没有发布Issue评论。
- 回滚：`git revert 5a9efef748b0240f79c82558d44d1196eb0e5777`。以后从正常本机地址使用，不依赖源码文件页面。
