# YiPex — Project Context

> **2026-11-06 · 工作台按负责人要求回退（VERIFIED，范围限定）**：原聊天明确恢复`ede8395d11449f46418e1485680ee1b3a1301268`。已以普通撤销提交`f87441bbf52f1f76f7711b0d62e75971b98cf074`逆序撤销后续8提交，完整受跟踪树与目标一致，历史仍保留；本机0.7.2/策略1.8已打开核对。正式三表、文章、研究与配置不变；较新策略候选留档但提示重新生成，未代跑付费生成。回退前801项/后752项均同一1F+1E，无新增失败。后续自动修订、方向保留与标题选择改造现已停用，下文及旧handoff相关状态均属历史。详情：[回退交接](handoffs/20261106_codex_restore_ede8395.md)。无官网/文章发布，不代表编辑验收通过，不改业务决策。

> **2026-11-03 · VERIFIED：工作台0.7.1源码及本机App已更新**。按负责人“依据内容策略V1修改选题、每次最好4个”及“远端一并更新版本”的明确授权，`yipex-growth` 默认main与本机main均为 `49fe46835b2467a6490bc85ad638be909c92ed0d`，VERSION/已签名本机App=0.7.1，[PR #19](https://github.com/xuejh9-png/yipex-growth/pull/19)已正常合并，保留上一轮0.7及发布可靠性成果。当前选题入口与证据见[0.7.1报告](https://github.com/xuejh9-png/yipex-growth/blob/main/docs/20261103_CONTENT_STRATEGY_V1.md)及[本轮交接](handoffs/20261103_codex_content_strategy_v1_four_topics.md)；[策略原文](handoffs/20261103_yipex_content_strategy_v1.md)仅确认编辑方向，示例不是产品/安全事实。内部评估8→目标4，当前真实批次只推荐3，不凑数；候选观点仍待人工核实。源码/本机更新 **不等于官网生产发布**，本轮NOT_DEPLOYED；下方0.6.9等版本为历史阶段，不是当前工作台版本，不覆盖其它官网/CRM事实与任务。

> **2026-10-23 · 工作台现行入口**：正式产品名只用 **YiPex 工作台**（D-067），负责人指定本次交付版本 **0.6.9**。源码与审计已合并 [yipex-growth PR #17](https://github.com/xuejh9-png/yipex-growth/pull/17)，main merge `72b7ee9e3a10e8bbf724ad44ab8c8a3b32185972`；当前工程入口为[审计与施工说明](https://github.com/xuejh9-png/yipex-growth/blob/main/docs/WORKBENCH-0.6.9-HANDOFF.md)和[系统图](https://github.com/xuejh9-png/yipex-growth/blob/main/docs/SYSTEM_MAP.md)。`yipex-content-factory` / `yipex_factory` / `.factory` / `growth_*` / 仓库名 `yipex-growth` / bundle ID 都是同一工作台的兼容技术标识，不能解释成多个旧产品。旧 DEEPSEEK_HANDOFF 已退为兼容指针；下方迁移来源指纹及旧名属于历史，不覆盖 D-067/D-071 或当前已验证版本。其它官网/CRM 决策与当前官网 P0 不由本次工作台体检改写。

> **给谁看**：只能读到本仓库（`my-ai-context`）的 AI 工具（ChatGPT / Codex / WorkBuddy 等）。
> 🔒 **本文件是已发布的权威项目上下文**（Issue #9 Goal B，2026-10-15 起）。
> 决策明细见同目录 `DECISIONS.md`；工程约束见同目录 `AGENTS.md`（发布版）。
> 工作区根目录的对应文件是**工作副本**；未发布的改动不得当作已批准内容。
>
> 原文说明：工作区 `PROJECT_CONTEXT.md` §0.5 曾规定"全项目只此一份、各仓库只放指针"，
> 2026-10-15 按 D-060 修订（见 `DECISIONS.md` 变更记录），原句保留在工作副本与备份中。
>
> **来源指纹**
> - 发布来源：工作区 `PROJECT_CONTEXT.md` ＋ `README.md`（§3–§6 运行信息）
> - 源文件 SHA-256：`a85b8e70…`（PROJECT_CONTEXT）· `c7652a31…`（README，2026-10-15 修订版）
> - 发布时间（UTC）：2026-10-15T03:05:00Z · 发布者：WorkBuddy

**更新**：2026-10-15 · **发布者**：WorkBuddy · **项目负责人**：产品负责人（用户本人）

---

## Goal

YiPex 是面向**新兴市场贸易**的**企业级稳定币支付基础设施**（B2B Fintech）。
本工作区承载围绕它的三条业务线，目标是：**对外获客 → 线索进表并跟进成交 → 内容与增长数据沉淀**。

**成功标准（按业务线）**

| 业务线 | 成功标准 |
| --- | --- |
| 官网 | 稳定对外可访问，表单能真实提交并落表，无遗留 404/403 体验缺陷 |
| 留资与 CRM | 线索不丢、不重复催办、SLA 按时升级，每周复盘按时送达 |
| 内容工厂 / 增长系统 | 产出"已批准内容 + 交付包"，并能用真实数据回答"内容带来了什么" |

---

## Architecture

> **这不是单体项目。** 三条业务线**代码独立、发布独立、故障域独立**，
> 通过**接口契约**耦合（表单字段名、`leadEndpoint`、批准正文指纹、`factory.db` 稳定 ID），
> **不是通过代码引用**。⇒ 改一处之前必须先确认它是否属于某个契约。

```
访客 ──▶ 官网静态站（Node 静态生成器 → dist/，英文 / 中文 /zh/）
            │ 表单 POST（leadEndpoint）
            ▼
        留资接收服务（无框架 Node；正式＝公司机器 systemd，开发＝Cloudflare Worker）
            │
            ▼
        飞书多维表格（CRM；唯一真实线索数据源）
            │ 卡片回调 / 巡检
            ▼
        本机常驻助手（长连接）：T+4 跟进卡 / T+24 升级主管 / 每周六复盘卡

内容工厂 / 增长系统（Python 3.11+ 纯标准库，本地 127.0.0.1:4180）
    选题 → 证据冻结 → Writer/Reviewer → 中文批准 → 英文/SEO → 素材
        → 实现 → 静态自检 → 人工浏览器验收
    数据：.factory/factory.db（jobs / agent_runs / events ＋ growth_* 表）
```

**代码仓库（独立于本上下文仓库）**

| 业务线 | 代码位置 | 远端私有仓库 |
| --- | --- | --- |
| 官网 | `yipex-v7.3/` | `github.com/xuejh9-png/yipex-website` |
| 留资与 CRM | `yipex-v7.3/scripts/`（含 `serverless/`） | 同上 |
| 内容工厂 / 增长系统 | `yipex-content-factory/` | `github.com/xuejh9-png/yipex-growth` |

> 契约明细见官网仓库的 `AGENTS.md` §12.1；工厂实现见 `DEEPSEEK_HANDOFF.md` + `docs/*`。

---

## Constraints

**红线速查（完整版在工作区 `AGENTS.md` 与官网仓库 `AGENTS.md`）**

1. `factory.db` 既有三表 `jobs` / `agent_runs` / `events` —— **一行都不许改**。
2. 批准正文（被 `approvedBodyHash` 等指纹钉住的篇目）—— **一字不许改**；改正文必须同步三处：
   工厂批准稿、官网 `src/content/*.mjs`、`verify-v73.mjs` 的哈希与计数。
3. 线索、客户名、邮箱、电话 —— **一律不落本机库**（只存假名化 `sha1(record_id)[:16]`）；
   对外输出先脱敏。
4. 密钥 —— **不入库、不入代码、不进命令行参数**；仓库只允许 `*.example` 模板。
5. 上线 / 发布 —— **先预览，后发布**；`S3 --prune` 永久禁用；本地重建 `dist/` **≠ 上线**。
6. 工厂测试是**红基线**，**不构成放过新回归的理由**（比失败集合，不比总数）。
7. 改字段名 / 常量 / 文案键之后 —— **全仓搜索旧值确认无残留**。
8. 版本目录 —— **一个版本一个文件夹一个入口，绝不制造第二份副本**。
9. **零第三方依赖是刻意选择**：工厂 Python 纯标准库；官网不引前端框架；图表手写 SVG；测试用 `unittest`。
10. 不擅自 commit / push / 改 git 历史 / 删文件 / 重命名目录 / 改接口契约（均需用户批准）。

---

## 文档地图（不要重复造第二套）

| 想要什么 | 看哪里 |
| --- | --- |
| **已确认决策 / 明确不做 / 红线 / 待确认 / 使用规则 / 变更记录** | 本目录 `DECISIONS.md`（**已发布权威**）＋ 工作副本 `PROJECT_CONTEXT.md` |
| 工程约束与流程底线 | 本目录 `AGENTS.md`（发布版）＋ 工作副本 `AGENTS.md` |
| 工作区总览、架构、运行方式 | 本文件「运行与模块速查」＋ 工作副本 `README.md` |
| 当前任务与遗留问题 | 本目录 `CURRENT_STATUS.md` ＋ 工作副本 `CURRENT_TASK.md` |
| 官网内容 / 双语 / 视觉 / SEO / 素材规则 | 官网仓库 `AGENTS.md`（`yipex-website`） |
| 给公司技术同事的说明 | 工作区 `给技术-*.md`、`云端-数据存哪-*.md` |
| 各版本交付报告 / 路线图 / 数据字典 | 工作区 `YiPex_*.md` |
| 失败基线（带测试 ID） | 本目录 `BASELINE_GROWTH_TESTS_2026-10-15.md` |
| 任务完成同步约定 | 仓库根 `SYNC_PROTOCOL.md` |

---

## 运行与模块速查（自工作区 `README.md` §3–§6 发布，2026-10-15 版）

### 主要模块

| 路径 | 职责 |
| --- | --- |
| `yipex-v7.3/src/pages.mjs` | 页面渲染入口（所有路由在此组装） |
| `yipex-v7.3/src/content/` | 长文正文数据（**一字不可改**，被验收脚本指纹钉住） |
| `yipex-v7.3/scripts/build.mjs` | 构建：清 `dist/` → 生成 25 双语路由 / 50 页 |
| `yipex-v7.3/scripts/verify-v73.mjs` | **主验收脚本**（内容指纹、路由、内链、响应式、schema） |
| `yipex-v7.3/scripts/deploy-s3.sh` | 发布到公司 S3（含快照与 `--rollback`） |
| `yipex-v7.3/scripts/serverless/` | 留资接收、SLA 巡检、飞书中转（Node，无框架） |
| `yipex-content-factory/yipex_factory/orchestrator.py` | 任务状态机与调度 |
| `yipex-content-factory/yipex_factory/pipeline_v2.py` | 生产流水线（Planner → Writer → Reviewer → 审批 → SEO） |
| `yipex-content-factory/yipex_factory/growth/` | 增长数据底座（`contracts` / `store` / `service`） |
| `yipex-content-factory/tests/` | Python 单元与集成测试（`unittest`，零依赖） |

### 运行命令

```bash
# 官网（Node ≥ 20，无 npm 依赖）
cd yipex-v7.3
node scripts/build.mjs          # 构建到 dist/（每次先清空）
node scripts/serve.mjs          # 本地预览 :4171
node scripts/verify-v73.mjs     # 主验收（需先 build；Playwright 解析链见依赖表）

# 内容工厂 / 增长系统（Python ≥ 3.11，纯标准库）
cd yipex-content-factory
./yipex web --open              # 本地 :4180（仅本机）
python3 -m unittest discover -s tests -t .   # 全量测试（当前为红基线，见 BASELINE 文档）
```

### 依赖表

| 依赖 | 用途 | 说明 |
| --- | --- | --- |
| Node.js ≥ 20 | 官网构建 / 验收 / 留资服务 | 无 `node_modules`、无 npm 依赖 |
| Playwright | 浏览器验收脚本 | 解析链：`PLAYWRIGHT_PATH` 环境变量 → 本机已知缓存路径 → 项目可达安装（2026-10-15 起可移植） |
| Python ≥ 3.11 | 内容工厂 | `dependencies = []`，纯标准库 |
| `swiftc`（macOS 出厂） | 编译 `.app` 原生窗口 | `build_mac_app.command` |
| AWS S3 / CloudFront（公司） | 官网正式托管 | 受限 IAM 用户；密钥只在 `~/.aws/credentials` |

**明确不使用**：前端框架、图表库（手写 SVG）、ORM、Web 框架（`http.server`）、测试框架（`unittest`）。

### 数据存储

| 数据 | 位置 | 备注 |
| --- | --- | --- |
| 工厂任务 / 增长数据 | `.factory/factory.db`（SQLite；`jobs`/`agent_runs`/`events` ＋ 8 张 `growth_*` 表） | 线索只存假名化 `sha1(record_id)[:16]` |
| 文章任务产物 | `content-jobs/<日期>_<题目>/` | 含正文、审核、交付包 |
| 本机密钥 | `.env` / `lead.config.json` / `~/.aws/credentials` | **全部不入库** |
| 线索真身 | 飞书多维表格 | 唯一真实线索源 |
| 官网产物 | `yipex-v7.3/dist/` → 公司 S3 | `dist/` 不入库 |
