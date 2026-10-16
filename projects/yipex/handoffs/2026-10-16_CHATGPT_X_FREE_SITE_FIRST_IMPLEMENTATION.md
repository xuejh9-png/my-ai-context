# Handoff — YiPex Growth 免费 X 发帖入口与官网先行发布门禁（2026-10-16）

- **执行者**：ChatGPT（GitHub 连接器直写代码，**没有** Mac 本地执行权限）
- **任务授权**：负责人当前对话明确「可以没问题，这次修改完之后我就去做测试，看整体可不可以，记得同时发布到官网」。这是授权在既有架构内推进实现与测试准备，**并不豁免 D-014 的正式生产发布前测试位预览及明确再次确认要求**。
- **Context revision pinned（GitHub 直接回读）**：`my-ai-context` `main` @ `40aec2533131f299a53d4be27f6ce388b93ae926`。
- **实现代码**：`xuejh9-png/yipex-growth` `main` @ `dc9712c337e8636d84f11b688c5370f0eaa5c859`，已由 GitHub API 重新回读。
- **状态**：源码已提交 **VERIFIED（远端存在、前端脚本静态语法验证）**；**Python 回归测试 NOT RUN / Mac App 编译 NOT RUN / 浏览器 E2E NOT RUN / X 真实发布 NOT VERIFIED / 官网生产部署 NOT_DEPLOYED**。
- **审查状态**：`REVIEW_REQUIRED`（跨本地 Swift + Python 服务 + 网页 UI 的发布状态机改动；须在 Mac 进行独立复验；未完成不得宣称可生产使用）。

## 用户已确认的方案边界

1. **X 不花 X API 的费用**：不申请付费 X Developer API、不绑卡、不使用任何自动发帖 API；只做 `https://twitter.com/intent/tweet?text=...` 网页预填。
2. 发布顺序：文章批准 → 官网实现/构建 → **测试位预览由负责人亲眼验收并批准** → 公司 S3 正式上线 → 分发页填入**该篇**规范英文站短链接并校验 HTTP 200/HTML/不跳转 → 自动生成一条英文 X 帖文与 UTM 链接 → 按钮打开浏览器预填 → 用户在 X 页面点击发布 → 回填真实帖文 URL 和数字 Post ID，明确标注`human_checked_post_url`。**打开发帖页不是已发布**。
3. 本轮优先单条 X 帖子，不做图片自动上传和整条 Thread 一键发布。与公众号接口互不影响；公众号真实发布另做验收。
4. **官网不能与 X 同一时刻无审批自动发布**：现有官网使用 `yipex-website/scripts/deploy-s3.sh`、公司 S3，D-014/D-015/D-016 禁止未经测试位/批准自动 `--yes`，永久禁止 `--prune`。本轮**未修改 yipex-website**，仅确保 X 无法抢在官网正式上线之前发帖；真正的官网文章发布仍由现有独立部署链路完成。

## 修改内容（仅 `yipex-growth`，未修改数据库、客户线索及密钥）

- `config/distribution.json`：X 适配器从 `x_api` 切换为 `manual_web`，不做自动发帖；平台使用说明同步换成免费方案。
- `yipex_factory/distribution/publish.py`：付费 X API 从可用发布适配器中移出；`get_publisher(x, live)` 无条件抛出禁止异常，即使旧凭据存在也无法从当前发布服务使用。
- `yipex_factory/distribution/platforms.py`：将 X 标成“免费网页版可用，但 API 未连接”，不会伪造已授权；官网 URL 检测拒绝非 HTML 或被跳转网页。
- `yipex_factory/distribution/service.py`：实现 `prepare_x_web`（状态/风险/QA/本篇官网 URL/单条上限门禁，不改变发布状态）与 `confirm_x_web`（用户明确核实过的 X status 数字 ID 备案，重复登记检查）；强制旧 X `publish_now(live)` 阻断；`set_official_url` 只接受本篇英文文章规范短路径。
- `yipex_factory/web.py`：接入本地受 Origin/Host 守卫保护的 `prepare-x`、`confirm-x` POST 路由。
- `yipex_factory/web_ui_distribution.py`：增加免费网页预填、复制内容、人工登记链接；未验证官网链接禁用对应按钮。修复既有详情错误处理引用变量笔误。单条为主、线程不给一键发布按钮。
- `mac/main.swift`：支持原生 WKWebView 内用户点击 HTTPS 新窗口链接交系统浏览器打开；`about:blank` 不创建外部页面。**尚未真实 Swift 编译**。
- `tests/test_distribution.py`：新增 8 个离线回归测试用例，覆盖禁用付费 X、官网门禁、Web Intent UTM、人工回填与重复记录、线程、界面控件等。**测试用例已写但尚未运行**。
- `README.md`：增补本次发布路径、约束与未验证状态；未升产品版本。

## 本次真实验证（严格区分）

- GitHub API `fetch_file` 回读上述代码、配置及测试源，并查询 `main` 最新 commit SHA：`dc9712c337e8636d84f11b688c5370f0eaa5c859`。
- 取 `web_ui_distribution.py` 中实际 `<script>...` 内容，在 V8 调用 `new Function(js)` 做**静态 JavaScript 语法编译** → `ok=true`，`script_chars=57367`（后续 UI 小修改不影响语法，但需 Mac 端再验）。
- 代码标记和结构静态检查：`config_manual=true`、`config_zero_autopublish=true`、`backend_x_live_blocked=true`、`routes_prepare=true`、`routes_confirm=true`、`mac_wk_ui=true`、`frontend_buttons=true`、新增测试用例数 = `8`。**这些检查不等于 Python 单元测试/网页真实测试通过**。
- 实际 Python/Node/Swift 的项目完整构建与单元测试：`NOT RUN`；本执行环境没有 Mac 开发副本，也无法从私有 GitHub 在本地网络克隆；绝不可伪造通过。

## 下一个具备 Mac 权限的执行者（WorkBuddy / Codex）必须做的事

1. 读此 handoff 及最新 `DECISIONS.md`、`AGENTS.md`、`CURRENT_STATUS.md`，先检查工作区和 Git 状态（不覆盖本机未提交成果）；将 `yipex-growth` `main` 安全同步至提交 `dc9712c...`。其他仓库不要因本任务推送、重置或修改。
2. **先测代码**：`python3 -m unittest tests.test_distribution -v`；再跑可用的全量 Python 测试，**按测试 ID 比对已记录的红基线，不得跳过/放宽断言**。重点人工核查 X URL 校验、HTML 非 200、网站未上线/已上线、重复发帖、字段存储与真实页面导航。记录错误与实际输出。
3. **编译并重打** `YiPex Growth.app`（现有 `build_mac_app.command`），运行原生窗口，在工作台 `平台` 看到 X「免费网页版」而非「已连接」；官网正式链接未核验时按钮灰色；校验**本篇**已上线文章后，单条帖子点「在 X 中发布」应打开系统默认浏览器并正确预填英文内容与 `utm_source=x`、`utm_content=variant_id`；**只打开窗口不点击最终发布不算成功**。
4. 官网端按现有代码与生产决策先本地构建/预览/验收，给负责人展示**测试位**并取得明确「可以」后，才执行已有公司 S3 发布脚本（`--yes`，**绝不 `--prune`）。验收站点 URL 的 HTTP 200、HTML、正确内容、双语、导航、移动端、表单与真实部署记录。**本次 ChatGPT 尚未执行这些操作**。
5. 最终有负责人明确同意进行 X 真实对外测试时，由负责人自己点击 X 最终发布；复制 `https://x.com/<account>/status/<numericPostID>`，在工作台登记，刷新确认状态区分「人工确认」与 API 真实返回。检查 UTM 跳转是否指向刚上线官网文章。
6. 记录本机真实测试、App 构建证据、官网测试位截图 / 负责人确认、实际生产部署（如获批准）及失败/遗留事项。交接更新到同目录**新的** handoff，不修改本文件。建议由另一个有权限的 Agent 对发布安全门禁做独立审查，完成后才能宣称整体通过。

## 遗留与风险

- **未验证**：Python 全量 / 单测，Mac Swift 编译及原生窗口实际打开 X、官网实际文章的 URL/内容校验，生产部署及网站→X 真正用户闭环。
- **待确认**：第一次真实对外发布的具体文章与负责人在测试位的验收意见；没有明确批准时，停在预览。
- **已知限制**：`check_url` 确认 200/HTML/无重定向，但不等于证明正文全文与批准稿一致；须按官网原有静态 QA + 浏览器人工复验。X 真实 Post ID 由负责人手工提供并确认，不是 X API 服务端独立验真。线程和图片自动发布不在本轮目标。
- **费用**：X API 调用应为零；DeepSeek 内容生成和公司 AWS 等现有运行费用另计，本轮没有新增订阅、绑卡或付费 API。

## 版本与回滚

- 本轮基准：`yipex-growth` `main` 的 GitHub 改动从 `fb973e5214981500c48b49df39ce22fb3cbb829c` 开始，至 `dc9712c337e8636d84f11b688c5370f0eaa5c859` 结束；**未改动 `yipex-website`**，产品版本号仍按既有规则，不因提交自动升版。
- 回滚前应复核仓库是否有后来人的改动；如需撤销这些共享提交，按实际顺序使用新的 Git revert 提交并复测，**不得强推/重置共享分支/直接覆盖本机未提交修改**。本次未触及线上，因此不存在本轮生产环境回滚动作。
