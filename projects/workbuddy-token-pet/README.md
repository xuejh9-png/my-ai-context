# workbuddy-token-pet（桌宠 + 用量面板）

代码仓库：`github.com/xuejh9-png/deepseek-whale-girl`（公开）
本机目录：`~/Desktop/WorkBuddy用量`

一套本地小工具：WorkBuddy / ChatGPT / Claude Code 的 token 统计页 + 桌面宠物。
纯 Python 标准库 + Swift 透明窗口，不装依赖。

口径要点：

- **已花费**优先读中转站 `GET /v1/usage`（钱包实扣），接口不可达才退回「本机日志 × 单价」折算。
- **今日 Token** 三来源合计；Claude 那一栏优先用中转站数（本机日志只覆盖部分请求）。
- 两个数不能互相验证、也不该相加 —— 见 `handoffs/20261028T1800_provider_usage_billing.md` 的对账表。

已知限制：中转站按自己的账务日切分；本机日志覆盖不全（429 重试、临时会话、compact 摘要不落盘）。
