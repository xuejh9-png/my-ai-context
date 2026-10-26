# Claude Code — 本机状态与配置说明

> 一页现状。检测证据见 `handoffs/2026-10-26-claude-code-relay-metering-audit.md`；接入与使用规则见 `CLAUDE.md`。
> **本文不含任何密钥、账号 ID、机器指纹或请求内容。**
> 最后核对：2026-10-26 14:48（GMT+8）。核对方式：实读本机配置文件 + 转发层日志 + 权限位。

## 1. 一句话现状

Claude Code 在本机**可用**，接入的是**第三方中转站**，不是 Anthropic 官方订阅。
出网需要「系统代理 + 本地转发层」两级配合，任一层不通都用不了。

## 2. 状态表

| 项目 | 现状 | 依据 |
|---|---|---|
| 客户端 | Claude Code **2.1.308**（官方 npm 包，`~/.local/bin/claude`） | `claude --version` |
| 首次启动 | 2026-10-22 | `~/.claude.json` 首次启动时间 |
| 模型标识 | `claude-opus-5-5`（中转站模型目录中的名字） | `~/.claude/settings.json` |
| 模型真实性 | 行为特征符合 Claude（算术、拒答、输出结构）；**是否为 Opus 5.5 未经独立证实** | 审计报告 §4、§5 |
| 接入方式 | 中转站 `api.aishop520.com`（前置 Cloudflare） | 转发层配置 |
| 凭证形式 | 中转站发放的 `sk-` 密钥，仅存于 `~/.claude/settings.json`，权限 `600` | `stat` |
| 计费 | 按中转站自建 credit 账本扣减 | 审计报告 §3.3 |
| 链路连通 | **通**。2026-10-26 14:35 连续请求全部 `200` | `relay.log` |
| 稳定性 | 偶发中断（502 / 504 / SSL 瞬断）**源于本地代理（VPN）异常**，非中转站问题；代理恢复即自愈 | 用户确认，2026-10-26 |
| CC Switch | 已安装 **4.0.18**（`/Applications/CC Switch.app`），Claude 侧为 `direct` 模式，**未接管**当前配置 | `~/.cc-switch/live-state.json` |
| 生效方式 | 配置为手写 `settings.json`；改完需重启 Claude Code 才生效 | — |

## 3. 链路

```
Claude Code 2.1.308
  └─ ANTHROPIC_BASE_URL → 127.0.0.1:8765   （本机转发层 relay.py，Safari TLS 指纹出站）
       └─ 系统代理 127.0.0.1:65532          （出境，出口不得为中国大陆）
            └─ api.aishop520.com            （中转站，前置 Cloudflare 校验）
                 └─ Anthropic 上游
```

**为什么需要转发层**：中转站前置的 Cloudflare 只放行浏览器类 TLS 指纹。
Claude Code 是原生二进制，既不能改指纹，也不读 `HTTPS_PROXY`，直连会 **403**（已验证）。
因此由本地 `relay.py` 用 `curl_cffi` 的 Safari 指纹代为出站，Claude Code 只需指向本地端口。

## 4. 关键文件

| 路径 | 作用 | 权限 |
|---|---|---|
| `~/.local/bin/claude` | 客户端本体 | — |
| `~/.claude/settings.json` | 唯一凭证与模型配置（含密钥） | `600` |
| `~/.claude/launch-claude.sh` | 启动器：先验代理 → 拉起转发层 → 进客户端 | `755` |
| `~/.claude/relay/relay.py` | 本地转发层（Python + `curl_cffi`） | `644` |
| `~/.claude/relay/relay.log` | 转发日志（只记方法、路径、状态码，不记正文） | — |
| `~/.cc-switch/` | CC Switch 数据库与状态；当前未接管 Claude | — |

## 5. 启动与恢复

正常启动：双击 `~/.claude/launch-claude.sh` 对应入口（或终端执行该脚本）。
启动器按顺序做三件事，任一步失败会弹窗并退出：

1. 检查代理 `127.0.0.1:65532` 是否在线 —— 不在线直接提示「代理没有开」；
2. 检查转发层 `127.0.0.1:8765`，不在线则后台拉起并等待约 3 秒；
3. 两者都就绪后进入 Claude Code。

排障顺序（由外到内）：

```bash
tail -30 ~/.claude/relay/relay.log      # 看状态码：200 正常 / 403 指纹被拒 / 502 代理不通
nc -z 127.0.0.1 65532 && echo proxy-ok
nc -z 127.0.0.1 8765  && echo relay-ok
```

`403` + `cloudflare-challenge` 标记 = 指纹被识别，需换代理出口或更新 `curl_cffi`；
`502` = 本地代理（VPN）断了，先恢复 VPN，通常随即自愈。

## 6. 安全边界

1. 密钥只存在于 `~/.claude/settings.json`（`600`），**不入库、不进 Issue / PR / 日志 / 聊天**。
2. 请求正文对中转站**必然明文可见**；是否留存、是否转售无法从外部判断。降低数据面风险
   的唯一有效动作是**减少经第三方发送的内容**，不是调网络配置。
3. 转发层不做解压、不改请求体，只做指纹与代理转发；日志只记录方法、路径、状态码。
4. 私有仓库读写权与模型调用权是两件事：能调模型不代表 Claude 已获本仓库权限。

## 7. 变更记录

| 日期 | 变更 |
|---|---|
| 2026-10-22 | 完成中转站接入：写入 `settings.json`、新增 `relay.py` 与 `launch-claude.sh`；实测直连 403、经转发层可用 |
| 2026-10-22 | `settings.json` 权限由 `644` 收紧为 `600` |
| 2026-10-26 | 完成计量与参数实测，证据与撤回记录见审计报告 |
| 2026-10-26 | 新建本文件，固化「状态 + 配置 + 排障」单页说明 |
| 2026-10-26 | 删除「已知问题」清单（服务商侧不可控，不在本仓库跟踪）；链路抖动归因更正为**本地 VPN 异常** |
