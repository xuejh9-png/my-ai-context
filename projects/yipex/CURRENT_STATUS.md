# YiPex — Current Status

> **本文件是发布版**，来源＝工作区 `CURRENT_TASK.md` ＋ 发布者本人的**实测**。
> 格式沿用 AI Context Hub 约定：**四态严格区分**，不得把推断写成 VERIFIED。
>
> **更新时间**：2026-10-14 · **发布者**：WorkBuddy

---

## VERIFIED（有可复现命令 / 磁盘或远端实际证据）

### V-1 代码仓库已上传到 GitHub 私有仓库，远端内容已回读校验
- `github.com/xuejh9-png/yipex-website`（官网）— **PRIVATE** — 远端 144 个文件
- `github.com/xuejh9-png/yipex-growth`（增长系统）— **PRIVATE** — 远端 **139** 个文件
  - ⚠️ **更正（2026-10-14，由 ChatGPT 独立审查发现）**：本行原记 **159**，那是**清理 `项目上下文/` 目录之前**的数字；
    该目录 20 个文件移除后应为 **139**。已按实测更正。原错误值保留在此，不抹去。
- 校验方式：`gh api repos/<owner>/<repo>/git/trees/main?recursive=1` 拉远端树计数；
  本地 `git rev-parse HEAD` 与 `git ls-remote` 一致。
- 证据命令：`gh repo view xuejh9-png/yipex-website --json visibility,isPrivate` → `PRIVATE / true`

### V-2 全历史安全核查：从未提交过凭据
- **两级扫描**（2026-10-14，WorkBuddy 实测）：
  1. **路径级** —— `git log --all --pretty=format: --name-only --diff-filter=A | sort -u | grep -iE 'lead\.config\.json|(^|/)\.env|credential|\.pem$'`
     → 官网零命中；增长系统仅命中空模板 `.env.example`。
  2. **内容级**（⚠️ 上一轮只做了路径级，**不足**；本节按独立审查意见补做）——
     `git grep -I -n -E 'sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|cli_[a-z0-9]{16,}|bascn[A-Za-z0-9]{10,}' $(git rev-list --all)`
     → 官网：仅 `lead.config.example.json` 的**占位符**（`cli_xxxxxxxxxxxxxxxx` / `bascnxxxxxxxxxxxxxxxxxxxx`）；
     **增长系统：零命中**。真实 appId 亦未出现于任何提交。
- 结论：两个仓库**全部历史**中既无凭据文件，**也无凭据内容**。真实凭据只存在于未跟踪的
  `lead.config.json`（官网）与 `.env`（工厂）。
- ⚠️ **方法学限制（诚实标注）**：以上为**正则模式**扫描，不是穷尽式熵扫描；
  不能证明"绝对没有任何可识别秘密"，只能证明**上述已知模式未命中**。

### V-3 代码仓库内不再有上下文副本
- 自造的 `项目上下文/` 镜像目录已从 `yipex-growth` 移除并推送；
  远端树复查 `grep 项目上下文` 无结果。
- ⇒ 上下文统一由本仓库（`my-ai-context`）承载。

### V-4 本地两个代码仓库工作区干净
- `git status --porcelain` 均为 0 行改动；`main` 与远端同步。

---

## REPORTED_UNVERIFIED（有来源，但**本发布者未亲自复跑**）

- **官网线上表现**（根路径 `/`＝英文、`/zh/`＝中文、`/about/` 等返回 200；不带斜杠的
  `/about`、`/zh` 返回 403；不存在的路径返回对象存储 XML 报错而非 404 页）——
  来源＝当日早些时候的实测会话，**本次未复跑**。
- **留资后端已在公司机器运行**（`/api/lead`、`/api/feishu/callback`，systemd；Cloudflare 已退役，
  仅剩一个空壳 worker 待删）—— 来源＝项目记录，**本次未做真机调用**。
- **CRM/飞书链路**（T+4 / T+24 / 周六复盘卡 / 长连接按钮回调）—— 来源＝项目记录，
  本次**未触发任何真实卡片刻度**。
- **工厂测试红基线**：`417` 项中 `5 failures + 1 error`（2026-10-13 14:33 实测）——
  **本次未运行测试**，数字不可当成本次结论。⚠️ 红基线**不构成放过新回归的理由**。

---

## PROPOSED（已提议，未执行或未完全执行）

- **P-1** 是否把官网仓库的**默认 `git push` 目标**从 Codex 团队的旧地址
  （`origin`）改为 GitHub（`github`）。现状：`origin` 保持不动，GitHub 是**新增远程**；
  切换只需 `git branch --set-upstream-to=github/main main`。**未执行，待用户决定。**
- **P-2** 后续是否用 `ach source-plan → source-publish --mode snapshot → source-verify`
  把两个代码仓库重做成**单提交干净快照**（当前上传包含各自完整历史，但已核查历史无凭据）。
  **用户 2026-10-14 选择「先按系统补齐上下文」，未选择重做上传。**

---

## BLOCKED / NEXT（需要用户授权、他人配合或外部条件）

1. **V0.6 第一件事**：`utm_content` 落库 ＋ 接入一个访问来源（GA4 或自建轻埋点）。
   **这两件不做，后续所有版本都在等数据。** 改线上端点需用户授权。
2. **两个官网遗留问题**（错误页、无斜杠 403）—— 方案已定稿并出交接文档，
   **属公司侧配置，需公司运维 / AWS 管理员执行**，AI 无权限。
3. **两个数字口径未确认前不得对外使用**：①「有效线索」口径；② 变体级归因。
4. ⚠️ **其他 AI 工具（Codex / ChatGPT）尚未各自验证读权限。**
   按项目规则：**"本机能读" ≠ "另一个 AI 工具能读"**；
   **不得因仓库存在就宣称已同步**。需要时用 `ach source-access` 逐工具记录。
