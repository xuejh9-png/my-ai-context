# Handoff · Issue #8 P0 分发回归：X 单步预填、去假审核、统一列表

- 时间：2026-10-20 17:55 (+08)
- 仓库：`xuejh9-png/yipex-growth`
- 分支：`main`
- 提交：`1d93c1b`
- 对应任务：GitHub Issue #8
- 状态：**源码、自动化测试、浏览器真实点击、Mac 安装包均已更新并推送**；
  WKWebView 原生桥的真人点击与平台真实发帖**未验证**（见 §5）

## 0. 一句话结论

已上线文章的单条 X 候选，现在只需点一次「打开 X 并填入文案」：后端在同一个受检操作里记录确认
并返回 X 预填链接；列表不再把渠道待确认渲染成「官网正文未审」的红色警告；官网同步收进工具栏，
9 篇文章仍在同一张列表里，数据和 UTM 映射一条没删。

## 1. 改了什么

| # | 问题 | 处理 | 位置 |
| --- | --- | --- | --- |
| 1 | X 要先「预览并确认」→ 刷新 → 再「在 X 中发布」 | `prepare_x_web` 接受 `NEEDS_HUMAN_APPROVAL`，**先验后记**：QA、红色风险、单帖、长度、官网英文链接全部通过后，才原子推进为 `READY_TO_PUBLISH` 并返回 `x.com/intent/tweet` | `distribution/service.py` |
| 2 | 公众号也要先确认一次 | `publish_now(mode=live)` 对公众号 `NEEDS_HUMAN_APPROVAL` 先走 `approve()` 再建草稿；只建草稿、不群发 | 同上 |
| 3 | 列表把渠道待确认当成红色「等待人工确认」 | `_needs_action` 只留 QA 失败 / 禁止发布 / 发布失败；新增 `_channel_action`：可打开 X / 待校验官网链接 / 可创建公众号草稿 / 已在 X 发布 / 草稿已创建 | `distribution/service.py`、`web_ui_distribution.py` |
| 4 | 独立「官网已发布」筛选 + 整张扫描卡 + 重复徽标 | 删筛选、删整卡、删徽标；「同步官网文章」按钮进列表工具栏，展开仍是扫描 / 线上检测 / 逐篇状态表 | `web_ui_distribution.py` |

版本 `0.6.1 → 0.6.2`；`CHANGELOG.md`、`README.md` 同步。

## 2. 门禁没有放水（逐条）

- 红色风险：`prepare_x_web` 在 `_x_ready_record` 里先拦；`approve()` 再拦一次。
- QA 未通过：同上（`qa.ok == False` 直接拒绝）。
- 线程（>1 帖）：先判线程再记录确认，**不会先确认再报错**。
- 超 280 字符、占位符未替换：同样在记录确认之前拒绝。
- 官网链接：必须 `https://yipex.tech/resources/{category}/{slug}/`、`official_url_verified`、
  `utm_source` 对应渠道为 X。
- 已发布（`PUBLISHED` 及之后）：`prepare_x_web` 仍抛「已经发布」，不能重复发帖。
- 公众号：只创建草稿，不群发；发布接口仍拒绝 X 的付费 API。

## 3. 验证

### 3.1 指定四个测试文件（基线 → 改动后）

```sh
python3 -m unittest tests.test_publish tests.test_distribution tests.test_website_sync tests.test_web_website
```

- `eb26632`（改动前）：`Ran 100 tests ... OK`
- `1d93c1b`（改动后）：`Ran 110 tests ... OK`
- 新增 10 项：单步确认原子性、红线/QA/线程不放行、已发布不可重开、列表动作语义、公众号草稿确认。

### 3.2 浏览器真实点击（Chromium，非 Mock）

- 脚本：Playwright + 本机 Chromium，1440×1000；证据 `docs/uat-issue8-20261020/`。
- 列表：9 张卡片；`data-v4-origin` 0 个；无「官网已有内容」整卡；0 条红色「等待人工确认」。
- 详情：`data-v4-approve` 0 个；「打开 X 并填入文案」2 个且可用。
- 点一次 → 弹窗 URL：`https://x.com/intent/tweet?text=...&utm_source=x&utm_medium=social&utm_campaign=...&utm_content=problem-01`；
  页面提示「X 发帖窗口已预填…」；控制台 0 错误。
- 点击后该条状态仍为 `READY_TO_PUBLISH`，没有被标成已发布。

### 3.3 真实数据

`2026-09-22_企业稳定币收款后-如何进行多订单分账与自动对账` 的单帖候选调用 `prepare-x`：
返回 `mode=manual_web`、正文含完整 UTM 链接、`approved=false`（原本已确认）、状态不变。

### 3.4 安装包

`./build_mac_app.command` → `YiPex 工作台.app`，`CFBundleShortVersionString = 0.6.2`；
App 以新版本启动并拉起本地服务（`/api/ping` 返回 `"version": "0.6.2"`）。

### 3.5 数据完整性

`website counts: scanned 9 / matched 4 / imported 5 / website_only 0 / conflict 0 / needs_mapping 0`；
`utm_index.json` 3 条 token 保留；当前 `PUBLISHED` 记录 0 条（本次没有真实发帖）。

## 4. 全量前后对照

`python3 -m unittest discover -s tests` → **535 项，1 失败（约 39 分钟，本机沙箱）**：

- 失败 ID：`test_codex_runner.CodexRunnerTests.test_recovery_never_kills_a_live_pid_when_ownership_does_not_match`
  （断言 `FactoryError not raised`）。
- 在改动前 `eb26632` 的干净 worktree 单跑同一用例：**同样失败**，同样断言。
- 结论：**基线已有，环境相关（沙箱看不到进程身份），本次零新增失败**。

## 5. 未验证

1. **WKWebView 原生桥真实点击**：本机无辅助功能权限（`System Events` 报 -10004），
   无法脚本化点击 App 窗口或改窗口尺寸。代码路径已核对（按钮 → `prepare-x` →
   `window.webkit.messageHandlers.openX` → Swift 仅接受 `https://x.com/intent/tweet`），
   但**没有真机点击证据**。
2. X 真实发帖：未发、未登记 `/status/` 链接，工作台保持未发布（符合规则）。
3. 公众号真实草稿：本机未配置公众号凭据，`publish_now` 会抛 `NotConfigured`；
   确认动作已记录，但草稿未真正创建。

## 6. 回滚

```sh
cd yipex-content-factory
git revert 1d93c1b
./build_mac_app.command
```

数据无需回滚：没有删改任何文章、分发记录、UTM 索引。
