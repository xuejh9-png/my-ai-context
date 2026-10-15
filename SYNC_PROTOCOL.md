# SYNC_PROTOCOL — 任务完成同步约定

> 建立日期：2026-10-15 · 授权：用户指令（AI Context Hub v0.3 实用化验收 第 4 条）
> 定位：**一个任务做完了，怎么让其他 AI 工具（不用再问用户）就能接上。**
> 原则：不加常驻 Agent、不加复杂服务、不为形式上传已有的 Git 历史。

## 四步（每个任务收工前走完）

| 步 | 动作 | 落点 |
| --- | --- | --- |
| 1 | **提交源码**（小步提交，提交信息写清"改了什么＋为什么"） | 对应代码仓库（`yipex-website` / `yipex-growth` / `investment-os`） |
| 2 | **推送 GitHub**（普通 `git push`，不强推、不重建历史） | 同上 |
| 3 | **记录证据**：代码 SHA、测试结果（真实输出/失败 ID）、未完成事项 | 写进第 4 步的 handoff |
| 4 | **更新共享上下文**：`projects/<slug>/handoffs/` 新增独立 Markdown（追加式，不覆盖别人的） | 本仓库（`my-ai-context`） |

## handoff 必须包含（缺一不算完成）

1. **Context revision pinned**：开工时实际读到的本仓库 commit SHA（开工先 `git pull --ff-only`）。
2. **被改源码的 SHA**：推送后的提交号（`git rev-parse HEAD`），并注明测试跑在哪个 SHA 上。
3. **测试证据**：真实命令＋真实输出；没跑就写"没跑"；失败带测试 ID（判回归比失败集合）。
4. **未完成事项**：未验证 / 待确认 / 已知缺陷，分三类写清。
5. **回滚方式**：一条命令或一组步骤。

## 状态口径（沿用 Issue #9）

- 四态：`VERIFIED` / `REPORTED_UNVERIFIED` / `PROPOSED` / `BLOCKED`。
- CI 未配置 ＝ `NOT VERIFIED`，不是 `PASS`（两个代码仓库目前都没有 CI）。
- 审查按风险选用（ROUTINE / MEDIUM / HIGH），不强制某个工具；HIGH 无独立审查 ＝ `REVIEW_BLOCKED`，停下是正确结果。

## 红线（违反任何一条，同步无效）

- 禁止上传任何密钥或生产客户数据（含截图、日志、聊天全文）。
- 禁止强推（`--force`）、重建历史、跳过审查直发重大变更。
- 新增未审查的敏感或重大文件：**先给清单，等批准，再发布**。
- 决策变更：新 ID 覆盖旧决策的效力，但**不抹去旧记录**。
- 各项目只用自己 slug 的目录（`projects/yipex/`、`projects/investment-os/`），不混放。

## 一个完整示例（2026-10-15 端到端试验）

见 `projects/yipex/handoffs/20261015T*_workbuddy_*.md`：
修官网构建脚本 → 提交 `6c4e694` + `839461e` → 推送 → 全新克隆出 `50 页` 构建成功 →
handoff 记录 SHA 与证据。ChatGPT 凭 GitHub 私有仓库读权限（2026-10-14 已对 investment-os
独立验证过同一通道）即可拿到源码、变更 diff 与测试证据。
