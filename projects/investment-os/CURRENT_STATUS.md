# Investment OS — Current Status

更新时间：2026-10-19
状态：Issue #1 A/B/C 已实现；Issue #4 Phase 1（小窗口 / 深色 / 窗口记忆 / 图标 /
桌面直装）已交付；#2/#3 未开始。源码本地提交 `310822b`，**未推送**（快照模式约定）。

## ⬆ 2026-10-19 13:57 Issue #4 Phase 1（VERIFIED）

### 桌面布局（已实测）

```text
~/Desktop/Investment OS.app          ← 真实 .app（24.57 MB，新图标，无箭头）
~/Desktop/Investment OS 源码         ← 源码仓库
~/Desktop/Investment OS              ← 隐藏兼容链接 → 源码
/Applications/Investment OS.app      ← 符号链接 → 桌面应用
~/Desktop/Investment OS — 启动       ← 已删除
```

- 只有一份真实 `.app`；Dock 固定项改为桌面路径，重复图标已消除。
- `install-app.sh` 改为装到桌面并维护 `/Applications` 链接；UUID 比较修复幂等问题。

### UI / 窗口 / 图标

- 今日三指数卡：1040/1200/1440 均一行三列；30 个响应式/主题组合 0 问题，最低对比度 5.39:1。
- 窗口记忆：默认 1120×720；保存/恢复/离屏钳制实测通过；`--quit` 维护命令。
- 图标：`desktop/brand/app-icon.svg` + 1024 PNG + `.icns`；Dock/Finder 已确认。
- 交易时段 5 轮：上证 3739.85→3742.51、600519 1336.80→1337.16、ETF 0.660→0.661。
- 账本 `iterdump()` 59 条语句与基线一致。

### 待办

- Codex 审查 `docs/DESKTOP_04_QUOTES_CODEX_REVIEW.md` Q1–Q9。
- #3 Stage A（本地只读盘点 + 回测可信度）→ #2 华尔街见闻授权调研。
- 建议把 WorkBuddy 工作区改到 `~/Desktop/Investment OS 源码`。

### 详细交接

`handoffs/20261019T055753006135Z_workbuddy_8585550517.md`

## ⬆ 2026-10-19 最新（WorkBuddy 实测，优先于下方旧记录）

### VERIFIED（本机）

- **“看不到实时盘面”的根因不是行情源**：2026-10-19 11:36 用项目 Provider 实抓，
  600519 = 1337.37、159567 = 0.659，与腾讯公开行情一致；腾讯/新浪/东财均可用。
- **刷新停在 10 天前**：`job_runs` 仅 3 条、全部 2026-10-09；`quotes_daily` 最新日期 2026-10-09；
  没有定时刷新。10-09 的失败是代理 `RemoteDisconnected`，不是永久故障。
- **桌面端没有盘中链路**：Provider 只有日线历史；桥接无行情端点；前端无轮询；
  冻结 Sidecar 不含 akshare/pandas。
- **桌面入口已恢复**：`~/Desktop/Investment OS — 启动` → `/Applications/Investment OS.app`
  （符号链接，不是第二份应用）。双击后进程路径确为 `/Applications/...`；
  二次打开仍 1 个外壳、1 个监听端口；关闭后 0 残留。
- **账本未被业务性修改**：启动 App 前后 `iterdump()` 59 条语句完全一致
  （文件哈希变化只是页面布局/WAL）；快照在
  `~/Desktop/InvestmentOS_backups/20261019-task1-baseline/`。
- **测试**：Python `49 passed, 2 skipped`；桥接 API `6 passed`；前端 `22 passed`；typecheck 0。
- **已知缺陷复现**：`verified_quotes` 先取最新日期再过滤演示价，在 `/tmp` 副本上可复现
  “最新日期只有 demo 时整只标的丢失”；正式库当前未触发。

### IMPLEMENTED（2026-10-19 12:08，待验收）

- **盘中行情**：`investment_os/data/intraday.py`（纯 stdlib）+ `GET /api/quotes`；
  腾讯主源、新浪/东财备源；55 秒内存缓存；60 秒轮询（休市 5 分钟）；不写账本。
- **前端**：新增 `#/quotes`「行情」页；今日页顶部新增「盘中参考」条；
  标题标注「正式估值用日线」；「实时行情覆盖」改为「日线报价覆盖」。
- **L-23 已修**：历史 success 不再写“全部标的已取到最新行情”，过期时显示
  “最近一次成功在 2026-10-09（10 天前），当前报价已过期”。
- **安装包**：`/Applications/Investment OS.app` 2026-10-19 12:08 构建，23.84 MiB；
  旧包备份 `~/Desktop/InvestmentOS_backups/app-before-install-20261019-120829/`。
- **验收**：5 轮抓取（午休时段，价格未变动）、断网演练保留 11 行并标「未更新」、
  账本 59 条语句与基线一致、两次启停无僵尸。
- **未做**：日线收盘价自动写入 `quotes_daily`（L-18 / Gate 3）；需单独批准。
- **待办**：Codex 独立审查（`docs/DESKTOP_04_QUOTES_CODEX_REVIEW.md` Q1–Q9）。

### QUEUED（Issue #2 / #3，排在 #1 之后，不并行）

- **#3 Stock_ana v2.0 阶段 A**：Mac 本地只读盘点原工程/报告/权重，复核前视泄漏与指标口径。
- **#2 华尔街见闻**：官方授权 / 可用性 / 条款调研，不批量抓取、不接生产。

### NOT_PUSHED

- 本地 `desktop/gate1` @ `af13eb5` 比 `origin/main`（`187249f`）多 16 个提交；
  按现有“远端只收快照、本地历史不传”的约定，未推送。

### 详细交接

- A/B：`handoffs/20261019T034039201627Z_workbuddy_11216fb29c.md`
- C：`handoffs/20261019T041133048288Z_workbuddy_032dcab974.md`

## ⬆ 2026-10-15 最新负责人澄清（优先于下方旧记录）

- **Y 标志图像归属已明确**：本机 Investment OS 工作区中尚未跟踪的 `Y标志图标.png` 属于 **YiPex 增长系统**，不是 Investment OS 资源。**不应上传到 Investment OS 仓库**。
- ✅ **归位已执行（2026-10-15，WorkBuddy）**：文件已从 Investment OS 工作区迁出，落到 YiPex 增长系统仓库 `mac/AppIcon-source.png`（提交 `aa63a2f`，已验证推送）；Investment OS 工作区此后完全干净（`git status` 空）。文件逐字节未改（SHA-256 `e3036d3c…`），桌面根目录的副本保留未动。安全检查：纯图标 PNG（1254×1254）＋ C2PA 内容凭证元数据，无个人数据/凭据/客户信息。**不上传 Investment OS 仓库的要求已满足**。
- 投资项目仍只上传已有批准范围内的源代码与文档，33 个本地 `artifacts/` 证据文件继续保留本地。

## ⬆ 2026-10-15 增补（WorkBuddy 实测）

### VERIFIED

- **快照与本地一致**：远端 `origin/main` @ `187249f`（单提交快照，"code only, no UI captures"，133 文件）；
  本地 `desktop/gate1`（166 文件）与远端差异**仅为 33 个 `artifacts/` 验收证据文件**
  （`git diff --name-only` 全部落在 `artifacts/codex-review|design-review|desktop-gate1/`）——
  即 **13 个本地提交的全部代码与文档内容已含在远端快照中**。
- **33 个证据文件是刻意排除**：源码接入时的批准声明＝「只把代码与文档上传到私有仓库，
  界面截图留在本机」（`--deny artifacts/*`，2026-10-14）；**不是遗漏，不要当待办补传**。
- **本地工作区干净**：仅 1 个未跟踪文件 `Y标志图标.png`（1.1 MB；接入计划注明"如属仓库可用 --include 添加"，未决）。
- **密钥复查**：未推送提交的 diff 用真实密钥格式模式（`sk-`/`ghp_`/`AKIA`…）扫描零命中；
  `.env.example` 为占位模板。

### 本地未发布（保持现状，按接入时的授权）

- `desktop/gate1`（13 个提交）与 `master` 的**提交历史**不上传 —— snapshot 模式的设计约定
  （远端只收干净快照，本地历史不动也不传）。
- ⚠️ 隐私边界提醒（沿用 `SOURCE_ACCESS_CHATGPT.md`）：私有源码内含种子数据里的财务快照常量；
  **在完成隐私审查前，不要上传完整本地 Git 历史、不要扩协作者、不要转公开**。

### 历史记录（2026-10-13 版，供追溯）

## VERIFIED

- 已创建并读回 Google Drive Pilot 文档，留作迁移来源。
- 当前会话的 GitHub 连接器已识别账号 `xuejh9-png`，只列出了 `deepseek-whale-girl` 仓库，尚未建立第二个仓库。
- 本地 AI Context Hub v0.1 工具已通过模拟两 Agent 在本地 bare Git remote 上分别写入独立交接日志并推送的自动化测试。**这不是 GitHub 远端验证。**

## REPORTED_UNVERIFIED

- WorkBuddy 报告其环境无法直接访问原 Google Drive 资料，但还没有测试新的 GitHub 私有仓库。
- Investment OS 的真实代码路径、分支、commit、运行状况、数据源、图表和回测完成情况仍未核实。
- Codex 对 GitHub 的读写能力和实际授权未测试。

## BLOCKED / NEXT

1. 创建独立公开仓库 `ai-context-hub`，上传不含私人资料的工具源码与文档。
2. 创建独立私有仓库 `my-ai-context`，经用户审查后上传本上下文 seed。
3. WorkBuddy 从 private remote 读、写并读回一条新日志。
4. Codex 独立读取 WorkBuddy 日志，再写、推送并读回自己的日志。
5. ChatGPT 重新从连接器查询远端最新文件与 SHA，核实已闭环。
6. 以上通过后才能停用原 Drive 作为共享资料来源。

## 风险

- 私有仓库误设为公开；旧 Google Drive 与 Git 版本同时写入造成双事实来源。
- Git 认证或网络无法访问；过时分支导致错误上下文。
- 没有证据就把 Agent 的总结当代码事实。
- 不得清理 Investment OS 的多个备份目录或擅自修改其代码。
