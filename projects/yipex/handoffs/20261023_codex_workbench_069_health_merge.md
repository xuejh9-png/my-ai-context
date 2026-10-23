# YiPex 工作台 0.6.9 · 体检、清理及主线交接

- 状态：VERIFIED；负责人本轮明确批准上传源码/施工说明、并入 main，指定最终版本 0.6.9，追加项目体检与清理授权。
- Context revision pinned：dbdb07bd0faf50655df7c52cb8ba0d150e0d9d97。
- 仓库：[yipex-growth](https://github.com/xuejh9-png/yipex-growth)。
- PR：[17，已合并](https://github.com/xuejh9-png/yipex-growth/pull/17)。
- 修改前 main：b7a61004d409a289165f531ee442c31c5a076d6e。
- 实测功能提交：2eedb8b60f9b1b6f4d1e6df87eb4b1cf3e9ba7c1。
- main 合并提交：72b7ee9e3a10e8bbf724ad44ab8c8a3b32185972；合并树与实测提交树完全一致。
- 本机已切回 main，工作树干净，与 github/main 一致；正式原生 App 0.6.9 已安装并重新打开。

## 当前事实与接手

产品只称 YiPex 工作台。历史技术目录 yipex-content-factory、包名 yipex_factory、.factory、growth_*、应用标识和仓库名保留兼容，均属于同一产品。旧名识别用于防重复实例与诊断，不能为追求零旧词删除数据模块、改授权身份或另建项目。

现行 README/AGENTS/CLAUDE/系统图已修正；旧 DEEPSEEK_HANDOFF 仅短指针，历史从 Git 追溯。D-071 批准文章的 WorkBuddy CLI 自动实现→检查→正式上线→中英线上核验→等待分发已入主线。10-22 真实 CLI/线上验收通过；10-23 没有重新部署官网、没有改官网并行工作，也不改变当前官网 P0 任务。

完整文件清单、根因、边界、清理及回滚见[代码仓库审计与施工说明](https://github.com/xuejh9-png/yipex-growth/blob/main/docs/WORKBENCH-0.6.9-HANDOFF.md)，以此作为工程接手入口，避免复制旧流程。

## 本机清理与运行证据

- 初查仅一个正式工作台运行，未发现旧 Growth 活跃。不能把存在旧 App 等同正在运行。
- 五份退役 App 已逐文件哈希/符号链接核验压缩归档后注销并移除，整个工作区仅留一份可启动工作台。
- 原生改 exec 直接控制服务 PID，SIGTERM 走 finally 取消当前 worker，回收自己创建的 CLI 进程组；不按名称批量杀 Node/WorkBuddy。
- App 0.6.9 固定可信签名编译/验证通过，Python 直接隶属原生 App；退出后服务 PID 和 4180 心跳均消失，重开成功。桌面授权 auth=2、证书要求84 bytes，无新弹窗。
- 打包拒绝覆盖运行中的正式 App；上一包压缩且逐文件核验后移除可执行备份，保留可恢复材料。
- 数据库只读 quick_check=ok；文章、任务库、知识库、.workbuddy、重要历史保留，未清空个人废纸篓。

退役包本机保存在 .factory/backups/mac-app/retired-apps-20261023.tar.gz，SHA-256 b888d7575ac97c7c2588b14f7f6b70f6a95840acb9d0a930549f9eda2d133868。当前有效回滚包为 .factory/backups/mac-app/20261023-120314-v0.6.9.yCI1iT/rollback-app.tar.gz。不把可直接启动的旧 App 放回日常入口。

## 真实验证

测试均对应 2eedb8b60f9b1b6f4d1e6df87eb4b1cf3e9ba7c1，merge tree 已比对一致：

- python3.12 -m unittest tests.test_shutdown tests.test_publish tests.test_workbuddy_unified -q：42 tests / OK。
- 全量使用 unittest.defaultTestLoader.discover('tests', top_level_dir='.') 执行：610 tests / failures=[] / errors=[tests.test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused]，KeyError: registered。与改前同一失败 ID，无新增回归；未删/放宽断言。
- git diff --check、Python AST、UI JavaScript node --check、bash -n build_mac_app.command、提交范围与已知真实密钥/密钥模式检查：通过。
- 实测新增服务关闭时取消真实子进程组、SIGTERM触发收尾；原生内容入口和版本、冷启动/退出/重开通过。
- 本机证据目录：/var/folders/ht/x34zzjy96797xqpvyqvgw7cw0000gn/T/yipex-github-069-20261023-s_vbeqqo，含改前patch/哈希、commit-suite.json/log、清理清单、原生启停证明。

## 遗留与回滚

- 已知缺陷：同一既有 registered 测试错误，未声称全量全绿。
- 未验证：未额外付费生成一篇新文章；自动续接为隔离集成验证，真实发布使用已有批准稿。没有新增 CPU/内存性能收益测量，也不将实施者体检称为独立审查。CI 未运行＝NOT VERIFIED。
- 待业务确认：无新增。
- 任务执行期间保持工作台运行；无新后台守护服务。
- 源码回滚：普通 git revert -m 1 72b7ee9e3a10e8bbf724ad44ab8c8a3b32185972，复验并重新打包；不强推、不重写共享历史。App/退役材料恢复按代码仓库说明操作。源码回滚不等于生产站点或数据回滚。

接手时先看 main、当前工作树和本轮审计，不要重新执行已完成的发布，不从旧 V0.x/工厂/Growth 交接重建另一个产品。
