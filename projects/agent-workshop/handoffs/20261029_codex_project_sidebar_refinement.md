# 项目侧栏验收反馈调整｜2026-10-29

- Context revision pinned：`dac9995c6293895565c574101895f386268262d7`，已 `git pull --ff-only`，无远端差异。
- 用户本轮直接要求：参照 ChatGPT 项目侧栏，新建对话不能埋在管理入口之后，不要分享。
- 源码仓库：`xuejh9-png/agent-workshop-cn`，分支 `opus-v12-handoff`。
- 修改前：`cda71e9925d98abd0e0d41ce8a03959dd1e83ff5`；被测实现：`1df4e334d7e28d3195ab0d64ca00b56c9b261cf5`；已推送含证据HEAD：`711b53c1a1efef4b79c2647ec86ff45aaa6ad481`。

仅调整 `app.js` / `index.html`：文件夹项目标题右侧放「⋯」和常显新建对话图标，下方直接列历史对话；资料和源码入口收进「⋯ → 项目设置」，保留重命名、主页和历史分页，没有分享入口。未改后端或权限模型。

被测提交实跑 `node --check app.js`（0）、`node --test tests/frontend.test.cjs`（12 pass，0 fail/skip）、Python3.13 `-m unittest discover -s tests`（91 tests in 3.775s，OK）；原测试无改动，失败集合为空。浏览器在原有临时fixture上实测新对话/历史保持、菜单键盘导航和焦点、目标项目资料、源码授权入口、桌面1280及375窄屏深浅色；检查与截图见源码 `evidence/v12/sidebar-refinement-20261029/`。临时fixture和标签已清理；真实8891打开更新界面，未触发真实模型调用或改动私人数据。

状态：局部工程验证 VERIFIED，视觉验收待负责人确认；ROUTINE / REVIEW_OPTIONAL，本轮没有另派独立审查。原G5结论和WorkBuddy文件工具限制不变。CI NOT VERIFIED，NOT_DEPLOYED，未合并main。未新发Issue或评论通知。

未完成分类：未验证——CI及本轮真实模型（本次只改导航）；待确认——负责人视觉验收；已知缺陷——本轮未发现，WorkBuddy文件工具既有限制保留。

回滚：在源码仓库 `git revert 1df4e334d7e28d3195ab0d64ca00b56c9b261cf5` 并刷新页面。
