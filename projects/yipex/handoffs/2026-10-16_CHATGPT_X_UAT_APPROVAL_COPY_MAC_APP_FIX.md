# Handoff — YiPex X 免费发布第一次真实 UAT：审批、文案、Mac 网页 App、线程登记（2026-10-16）

- **执行者**：ChatGPT（GitHub 连接器，直接修改 `yipex-growth` 的 main；无用户 Mac 文件和浏览器控制权限）
- **来源**：负责人提供真实 YiPex Growth 界面和 X 发帖截图，指出：文案不自然 / 内容与业务机制不匹配；希望直接打开 macOS Safari 加入 Dock 的 X 网页 App；「确认可以发布」无实质效果；界面显示 `{{ARTICLE_URL}}`、`[object Object]`、`InvalidTransition`。这属于**用户实际 UAT 反馈**，不是新业务事实或对外产品主张。
- **Context revision pinned**：`my-ai-context` main @ `876d870679bb14042a871cc8f4ad0fe1e518cd71`（开工时通过 GitHub 远端查询）。
- **修改仓库**：`xuejh9-png/yipex-growth`，基线 `a91e9d007a984d6a9e09f15144f9b3738f58d3f1`，当前 `dc1811f5db0de1f9084dd5a9c42faf58afa65105`。未改产品版本号；未改 `yipex-website`、生产线上、密钥或 `factory.db` 既有表。
- **状态**：代码提交已远端回读，JavaScript 静态语法 + 局部 DOM 模拟 **VERIFIED（限此范围）**；**Python unittest NOT RUN，macOS swiftc NOT RUN，原生 Mac/X Safari 网页 App 集成 NOT VERIFIED，真实平台没有由本次 AI 再发布任何帖子**。
- **风险**：MEDIUM，跨状态机/HTML/Swift 的用户可见交互修复；**REVIEW_REQUIRED（待本机代码/安全审查与回归）**。

## 根因及修复

1. **`InvalidTransition`**：旧版对 `READY_TO_PUBLISH` 等已经批准的内容仍显示「确认可以发布」，再次点会调用状态机 `READY_TO_PUBLISH → READY_TO_PUBLISH`，抛异常，HTTP 500。 
   - 服务端 `DistributionService.approve` 对 `READY_TO_PUBLISH/SCHEDULED` 变为**幂等确认**（返回 `already_approved`，不添加历史记录、不改变状态）；`PUBLISHED` 等不可审批状态拒绝；未通过 QA / red 不放行。
   - UI 只在真正 `NEEDS_HUMAN_APPROVAL` 时显示「预览并确认内容」，点击前展示实际待发布文字、链接与最多三条审核提醒；其余待发布状态显示已确认。
   - `web.py` 捕获 `InvalidTransition` 并返回可理解的 HTTP 409，避免技术堆栈泄漏给用户。
2. **占位符和错误的来源文字**：旧 UI 直接渲染 `{{ARTICLE_URL}}` 而实际发送时才替换；旧数据中的来源字段可能为对象，导致 `[object Object]`。
   - UI 展示的 X 帖文预览改为替换实际 `landing_url` 的文本，并按链接 23 字符大致计算 X 字数。
   - `_public_record` 对旧来源对象采用现有 `tracking.expected_source_label(landing_url)` 的确定性归因规则进行字符串归一化；前端也不直接渲染对象。
3. **文案质量**：截图帖子含未经明确事实支撑的拟造客户情景和可能绝对化的因果断言，旧 QA 主要覆盖数字/禁词/结构，不能证明语言符合专业客户。
   - `prompts/channel_x.md` 从 0.4.0 → 0.4.1：优先对齐批准英文文章的具体机制、主体、因果与限定，不允许凭空创建真实客户案例、夸大措辞；每个内部理由应能定位到来源文字。
   - X `temperature` 从 0.7 → 0.45，降低波动。**仅影响以后重新生成的候选，不会修改已批准的内容或已发出的 X 帖子；提示词改进不等于真实文案评测完成。**
4. **Safari 加入 Dock 的 X 网页 App**：
   - X 免费 Web Intent 从 `https://twitter.com/intent/tweet?` 切到 X 当前域名 `https://x.com/intent/tweet?text=...`，不调用付费 X API。
   - Mac `WKWebView` 增加**白名单原生桥** `openX`：只接受主框架传来的 `https://x.com/intent/tweet` 且带 `text` 的 URL，然后调用 `NSWorkspace.shared.open`。macOS Sequoia 及以后对符合 X Safari 网页 App scope 的 URL 可优先路由到 Dock 网页 App；不能命中时使用系统浏览器。**必须在负责人实际 macOS 上验证**，不假设所有版本都生效。
   - JS 若检测原生桥可用，就用它发给 macOS，普通浏览器沿用原 Web Intent 窗口路径。
5. **线程误登记**：旧版多条 X 帖文组成的线程，虽然不给一键预填，仍出现「登记已发布」，可用单个帖文 URL 假装整条线程发布完毕。
   - 服务端 `confirm_x_web` 明确只接受单条 `content`；前端线程隐藏登记按钮并解释原因；用户可选单条变体测试。
6. **免费模式误报连接缺失**：首页 `gaps` 检查改为 `not (connected or usable)`，X 免费网页版不会被误记为必须购买 API 连接。

## 代码位置

- `yipex_factory/distribution/service.py`：审批、对象归因、只允许单条 X 的人工回填、平台 gaps。
- `yipex_factory/web_ui_distribution.py`：显示真实发帖预览、清晰审批按钮和确认弹层、单条和线程差异、Mac 原生桥调用。
- `yipex_factory/web.py`：发布状态冲突转成 HTTP 409。
- `mac/main.swift`：安全 X 网页 App 交接桥（不会自动发帖）。
- `prompts/channel_x.md` + `config/distribution.json`：事实锚定的文案规范、温度调整。
- `tests/test_distribution.py`：新增审批幂等、旧来源对象、可见状态与文案预览等测试，并扩展 X URL 域名与线程登记门禁回归（**只是写入，没有运行 Python**）。

## 本次实际验证证据（不许当作端到端验收）

- GitHub `main` 回读提交 SHA `dc1811f5db0de1f9084dd5a9c42faf58afa65105`。
- 获取 **GitHub 刚提交的** `web_ui_distribution.py` 内联 JavaScript，对完整源码执行 `new Function(js)`：`PASS`；再提取真实 `recordCard` 函数并在模拟依赖下渲染两组记录：
  - 单条：`single_has_receipt=true`；
  - 线程：`thread_cannot_false_record=true`；
  - `placeholder_hidden=true`；
  - `review_only_when_needed=true`；
  - `safe_mac_bridge=true`、`backend_thread_guard=true`、`python_tests_written=true`。
- 静态回读验证 `idempotent_approval`、`domain_x`、`prompt_version=0.4.1`、`temperature=0.45`、`InvalidTransition` 处理等标志存在。
- **NOT RUN**：`python3 -m unittest tests.test_distribution -v`、全量失败基线集合对比、macOS `swiftc` 编译、Safari X PWA 真机跳转、真实发布/回执。不可把静态和模拟结果当作这些验收。

## 下一个能访问用户 Mac 的执行者必须完成的事情

1. 先安全同步 GitHub `my-ai-context` 与 `yipex-growth` 的最新版本；检查本机未提交修改、旧版 `.app` 是否仍在运行；**不能覆盖本机批准正文、.factory 数据库或已发帖记录**。
2. 执行 `python3 -m unittest tests.test_distribution -v`，记录真实测试 ID/失败集；再跑完整测试，比较基线的失败集合，确保没有新增回归。
3. 用仓库既有 `build_mac_app.command` 重编译 `YiPex Growth.app`（Swift 协议及 `NSWorkspace.shared.open` 必须能编译）。打开真实 App，确认反复点审批不出现 InvalidTransition、内容先展示预览，记录中旧 `[object Object]` 不再出现，URL token 被正确替换。
4. 测试一条**未实际发布的**单条候选：点击 X 免费发布，优先进入 Dock 内 X 网页 App；若系统打开默认浏览器，确认系统版本、Safari App URL/scope 及 `x.com/intent/tweet?text=` 行为；最重要的是**文本和 UTM 链接必须完整预填**。仅打开窗口不算发布。
5. 测试三条组成的线程：不能直接登记整条为已发布。避免重复发布负责人截图里已经发出的 X 旧帖子。
6. 人工对照源文章审查新生成的至少三条 X 草稿（忠实于批准稿、是否有虚构客户、有没有绝对化断言、英文是否自然）并记录缺陷。提示词优化不能用「测试通过」替代真实编辑评审。
7. 本轮**不动官网的 S3 或公众号生产环境**。如后续需要正式发布官网，继续遵守 `D-014` 先测试位、负责人明确同意后再执行。
8. 用新的 handoff 记录本机真实命令输出、截图验收和所有已知异常（不能覆盖当前 handoff）。

## 未完成事项与风险

- **未验证**：上述本机 Python/Swift/网页 App/真实 X 文案验收、实际用户机器上是否有不同于 GitHub 的旧代码或被卡住的进程。
- **待确认**：如果 macOS 低版本不能按 scope 打开 Safari 网页 App，是否需要引入更复杂的 App 选择机制（暂不做，避免额外权限和维护）。
- **已知限制**：当前人工提供的 X Post URL/ID 只证明用户确认，非 X 官方 API 验真；AI 并未替用户编辑/删除已发布的帖子；本轮 prompt 更改不自动更新现有草稿。网站内容仍需独立执行批准和真实部署流程。
- **回滚**：如真机验收出现回归，在确认分支无其他新增变更后，针对本轮的已共享提交用**新 revert 提交**撤销，按实际依赖逆序逐个回滚并重新测试。不可强推/重建 Git 历史/删除本地数据；生产线上本轮没有部署，不涉及生产回滚。
