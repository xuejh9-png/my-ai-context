# Append-only handoffs

每个 Agent 使用 AI Context Hub 的 `handoff` 命令生成新 Markdown，文件名采用 UTC 日期 + agent + 随机标识。禁止覆盖和删除其他 Agent 的日志。

输入包括任务、结果、证据、风险、下一步及状态；写入后使用 `sync-push`。

首次三方连接测试暂未通过；此目录目前仅有规则说明，**没有真实 Agent 的执行日志**。
