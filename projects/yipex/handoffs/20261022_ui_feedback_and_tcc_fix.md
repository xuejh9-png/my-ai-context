# 2026-10-22 工作台界面反馈修复（发布状态 / 创建入口 / 候选密度 / 启动与权限）

> 触发：负责人 2026-10-22 12:00 前后的四张截图 + 两条追加反馈
> （「这些全部发布过了」「这里拥挤」「七条有点多」「只留半自动和 AI 自动」「选一个题目要这么久」
> 「每次打开都弹桌面权限」「本地服务没能启动」）。
> 范围：`yipex-content-factory` 工作台界面与服务端状态口径；**未改官网、未改 CRM、未发线上**。

## 1. 六件事与根因

| # | 现象 | 根因 | 处理 |
|---|---|---|---|
| 1 | 6 篇已上线文章显示「已完成（未发布）」，详情里还给「发布到 yipex.tech」按钮 | 徽标只认 `metadata.publish.status == succeeded`；官网导入的 6 篇没有这个字段（它们本来就在线上，`official_url_verified=true`） | `FactoryApp._publish_view()` 统一发布证据：App 内发布成功 / 官网导入已验证，两者任一成立即「已发布」；`publish` 随任务下发，前端已发布只给中英文链接，不再给发布按钮 |
| 2 | 创建区一行里塞着按钮 + 「已写内容记忆：占用 7 条（共登记 7 条）…」 | 状态说明和主操作挤在同一行，且两个数字重复表达同一件事 | 按钮单独一行；说明缩成一行小字，条数移到鼠标悬停提示；候选卡底部的长统计也压成「可生产 N 个 · 本次费用 ¥X」 |
| 3 | 三个创建入口太多 | 手动输入与选题两条链路并存，标题输入框只在手动模式可见 | 只留「半自动选题」「AI 自动推荐选题与标题」；标题输入框保留但常隐、只作为候选标题的落点，不参与原生校验；`POST /api/jobs` 接口保留，仅界面不再走 |
| 4 | 候选卡字段多、一屏放不下；生成要等 1–2 分钟 | 每张卡 6 行 dl + 3–5 个标题单选项；自动模式一次要 15 个候选 × 4 个标题，实测输出 23–27k tokens | 卡片改为「核心问题 1 行 + 3 个标签 + 可选历史相近提示」；标题只露推荐项，其余折叠；自动模式 5 个候选（上限 8）、每个 2–3 个标题；提示词升 1.1.0 |
| 5 | 打开 App 报「本地服务没能启动，等了 45 秒」 | 冷启动要等 login shell + Python + SQLite；2026-10-22 后台跑全量测试时实测 2 分半才就绪，45 秒超时后停在错误页，而服务其实已经起来了 | 等待上限 45s → 180s，每 12 秒写一行等待日志；超时文案给出「Address already in use」的排查方向 |
| 6 | 每次打开都弹「想访问桌面文件夹」 | 本地签名证书**没被系统信任**（`find-identity -v -p codesigning` 为 0 个）：codesign 能出包，但 macOS 不认这个身份，桌面授权退化成按**二进制 cdhash** 记账 —— 重打包一次哈希就变一次，于是每次都问 | 把 `YiPex Local Code Signing` 加为「代码签名」信任；重打包后 TCC 记录从 40 字节的 cdhash 要求变成 84 字节的证书要求（见 §3 证据）。打包脚本增加「证书是否受信任」预检，证书脚本补上信任步骤 |
| 7 | 生成候选期间点「确认选题」没反应 | `plan_topics()` 把整段模型调用放进 `mutation_lock`，30–120 秒里所有写操作排队 | 模型调用移出写锁，锁只保护计划文件落盘与清理 |

## 2. 改了哪些文件

| 文件 | 改动 |
|---|---|
| `yipex_factory/web.py` | 新增 `_publish_view()`；`_public_job()` 用它决定 `state_label` 并下发 `publish` |
| `yipex_factory/web_ui.py` | 两个创建入口；方向/候选区提到表单前面；紧凑候选卡；重复提示仅在程序判为相近时出现；确认按钮吸底；已发布/导入任务不再显示门禁墙与空正文占位；能力检查提示语 |
| `yipex_factory/topic_planner.py` | `CANDIDATE_TARGETS` auto 4–8、`CANDIDATE_DEFAULTS` auto 5 / semi 4、`TITLE_CANDIDATE_RANGE` 2–3 |
| `prompts/topic_planner.md` | 候选 4–8、每个 2–3 个标题；`prompt-version` 1.0.0 → 1.1.0 |
| `config/models.toml` | `topic_planner.estimated_output_tokens` 16000 → 8000（上限仍 32000 作截断保护） |
| `mac/main.swift` | 启动等待 45s → 180s，加等待日志与更准确的超时说明 |
| `build_mac_app.command` | 签名前检查证书是否在有效身份里，未受信任时明确告警 |
| `mac/创建本地签名证书.command` | 新增「设为代码签名可信」步骤；已存在证书时先自检信任状态 |
| `tests/test_publish.py` | 新增 3 项：导入已发布 → 已发布；未验证导入 → 仍未发布；App 发布成功 → 已发布 |
| `tests/test_v16_topics.py` | 前端契约改为「两个入口、semi 默认、标题不参与校验、提交只走主题创建」 |
| `README.md` / `docs/V1.6-DELIVERY.md` / `CHANGELOG.md` / `VERSION` | 同步口径，版本 0.6.6 → 0.6.7 |

## 3. 证据

- 发布状态（真实库）：`_public_job` 对 9 个历史任务全部返回 `已发布`，其中 6 个 `source=website_import`、3 个 `source=app`。
- 界面：无头 Chromium 对同一份 `INDEX_HTML` 截图核对（创建区 / 候选卡 / 历史卡 / 详情抽屉），历史卡 9 张全为绿色「已发布」；导入任务抽屉只剩「已发布到 yipex.tech + 中英文链接」，无门禁墙。
- TCC：修复前 `kTCCServiceSystemPolicyDesktopFolder` 的 csreq 为 40 字节 cdhash 要求；信任证书并重打包后变为 84 字节
  `identifier "tech.yipex.content-factory" and certificate root = H"6006f95b…"`。
- 签名：`security find-identity -v -p codesigning` 从 0 个有效身份变为 1 个；`codesign --verify --strict` 通过。
- 启动：`YiPex 工作台.app` 冷启动后 `http://127.0.0.1:4180/` 返回 200，`/api/dashboard` 报 `version 0.6.7`。
- 测试：`tests.test_publish`、`tests.test_v16_topics`、`tests.test_ui_settings_save` 共 57 项通过；
  `tests.test_web`、`tests.test_ui_settings_save`、`tests.test_workbench_v060` 共 54 项通过。

## 4. 遗留 / 未验证

- **未实测新规模的真实选题耗时**：改动后两次真实 DeepSeek 选题调用都没返回（一次 21 秒内失败、
  一次挂起 14 分钟未响应），为避免继续占用额度与卡住写锁，已终止并重启服务。按输出 token 推算
  23–27k → 约 7–9k，耗时预计从 100–120 秒降到 35–45 秒；**这是推算，不是实测**。
  另外：上游无响应时 `_call()` 没有整体超时，建议下一步给 provider 加请求超时（本次未改）。
- **全量测试在负载下不稳定**：本轮全量 581 项出现 3 failures + 1 error，全部是 `test_web` 的异步任务等待超时与
  `test_codex_runner` 的进程归属断言；单独跑同一批模块时通过。改动前基线全量也有 5 failures + 2 errors（同类）。
- **窗口窄屏/WKWebView 实机未点验**：只在 1360px 视口下用 Chromium 核对；App 内 WKWebView 的实际渲染由负责人打开确认。
- **导入任务的费用显示**：6 篇导入文章仍是「实际费用 待结算」，因为历史上没有费用记录；本次未改。

## 5. 回滚

- 代码：`git revert <本次提交>`；或检出 `v0.6.6` 重新打包。
- App：`./build_mac_app.command`（VERSION 改回 0.6.6 即可）。
- 证书信任：`security remove-trusted-cert -d <证书>`（或「钥匙串访问」里取消「始终信任」）。
- 无数据库结构变更、无线上发布、无官网改动。
