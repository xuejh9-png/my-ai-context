# 检测报告 — Claude Code 中转站计量与参数篡改实测（2026-10-26）

- **任务**：用户询问如何判断中转站是否使用真模型、是否「注水」。要求在真实链路上实测，不只给方法。
- **范围**：只读探测 + 少量付费请求（合计约 3 万输入 token）。**未修改任何服务端或本地转发代码**；仅把 `~/.claude/settings.json` 权限从 `644` 收紧到 `600`。
- **结论（一句话）**：**模型大概率是真的 Claude；但计量账本是伪造的，且 `max_tokens` 被完全无视。注水发生在「token 计数」层，不在「换便宜模型」层。**

---

## 1. 当前链路（实测确认，非推断）

```
Claude Code 2.1.308（官方 npm 包 @anthropic-ai/claude-code）
  → ANTHROPIC_BASE_URL = http://127.0.0.1:8765（本机转发层 relay.py，curl_cffi impersonate=safari17_0）
  → 系统代理 127.0.0.1:65532 出境
  → 小猫中转站 api.aishop520.com（前置 Cloudflare）
  → Anthropic 官方 API
```

配置位置：`~/.claude/settings.json`（key 为 `ANTHROPIC_AUTH_TOKEN`，**未记录于本仓库**）。
启动入口：`~/.claude/launch-claude.sh`；转发层：`~/.claude/relay/relay.py`；日志：`~/.claude/relay/relay.log`。

**转发层必要性已验证**：不经转发层、直接用 `curl` 经同一代理访问 `https://api.aishop520.com/v1/models` → **HTTP 403**。即 Cloudflare 只放行浏览器类 TLS 指纹，原生客户端无法直连。该结论与 `relay.py` 注释一致。

---

## 2. 实测结果总表

| 检测项 | 方法 | 结果 | 判定 |
|---|---|---|---|
| 模型真假 | 多步算术题、拒答行为、输出格式 | 算对（94 元）；拒答与排版符合 Claude 特征 | 大概率真 Claude |
| 上下文是否截断 | 2 万字符长文，关键串埋在 60% 处 | 完整处理，`cache_creation_input_tokens=6177` 与长度吻合 | 未发现截断 |
| 输出是否被砍 | 要求 100 行 | 给满 100 行，`output_tokens=547`，`stop_reason=end_turn` | 正常 |
| **计量是否真实** | 同长度 3000 字符，重复 vs 随机 | **2455 vs 10449（差 4.25 倍）** | **伪造，注水** |
| **max_tokens 是否生效** | 设 4 / 设 16，均要求写长文 | 实际输出 **862 / 843** token | **完全被无视** |
| 响应是否原样透传 | 检查 `usage` 字段 | 出现 `credit_unit`、`credit_usage`、`credit_unit_plural`——**官方 API 无此字段** | 自建账本 |
| 模型目录真假 | `GET /v1/models` | 所有 `created_at` 均为 `2024-01-01T00:00:00Z` 占位；列出 `claude-fable-5-1` 但实际调用 **502** | 手写假目录 |
| 响应来源 | 检查 message `id` | `msg_956661e0fa5e42ccabf897e04825f8e8`（32 位十六进制）；官方为 25 位 base62（如 `msg_01XFDUDYJgAACzvnptvVoYEL`） | 中转站自行编号 |
| 代理层级 | 检查响应头 | `x-request-id` 为 4 个 UUID 逗号串联；`x-frame-options: SAMEORIGIN, DENY` 重复累积 | 多跳改写链 |

---

## 3. 关键证据（原始数据）

### 3.1 计量随内容重复度暴涨

方法：同一 `max_tokens`、同一模型，仅改变正文是否重复。

| 正文 | `input_tokens` | `cache_creation` | `cache_read` | 合计 |
|---|---|---|---|---|
| 随机无重复 3000 字符 | 4 | 2451 | 0 | **2455** |
| 重复相同 3000 字符 | 0 | 1866 | **8583** | **10449** |

真实 tokenizer 下，重复内容压缩率更高、token 只会更少。此处反向增长 4.25 倍，且增量全部落在 `cache_read_input_tokens`——**用户未发送的内容被计费**。

非单调性进一步佐证（同样为重复文本）：

| 正文字符数 | 合计 token |
|---|---|
| 500 | 751 |
| 4000 | 11987 |
| 8000 | 13036 |

4000 字符计入 11987、8000 字符仅计入 13036，说明计费与实际内容量无稳定函数关系。

### 3.2 `max_tokens` 被改写

| 请求 `max_tokens` | 实际 `output_tokens` |
|---|---|
| 4 | **862** |
| 16 | **843** |

官方 API 会硬性截断在 `max_tokens`。此处稳定输出约 850 token，说明请求参数被中转站重写。

### 3.3 `usage` 中出现官方不存在的字段

```json
{"cache_creation_input_tokens": 2757, "cache_read_input_tokens": 9390,
 "credit_unit": "credit", "credit_unit_plural": "credits",
 "credit_usage": 0.014638017247097844,
 "input_tokens": 0, "output_tokens": 55}
```

`credit_*` 系列字段不存在于 Anthropic Messages API。同时 `input_tokens` 恒为 0（被迁入 cache 字段）。

### 3.4 链路在测试中真实中断一次

`2026-10-26 14:09:16`，连续 4 条错误：

```
SSLError: BoringSSL SSL_connect: Connection closed abruptly ... api.aishop520.com:443
ConnectionError: Failed to connect to api.aishop520.com:443 over proxy 127.0.0.1
```

表现为客户端收到 `502 Bad Gateway`，约 1 分钟后自恢复（代理瞬断）。**说明该链路存在真实的可用性抖动，非理论风险。**

---

## 4. 判定

1. **「换便宜模型」这种注水：未发现证据。** 模型行为、拒答风格、算术准确度、输出结构均符合 Claude 特征；`fable-5-1` 返回 502 也说明它并非「什么都能糊弄」，而是部分上游确实没接。
2. **「计量虚高」这种注水：证据充分。** 账本由中转站自建，字段、编号、缓存计数全部可被改写，且已观测到 4 倍级虚高与参数篡改。
3. **对该用户的直接后果**：无法通过任何界面显示的 token 数判断真实消耗；`max_tokens` 预算保护失效，单次成本不可预测。

---

## 5. 局限与未验证项（不得当作已确认）

- **无法证明上游具体型号**。判定依据仅为行为特征，样本量小（每模型 1–2 次），未做多次统计。若要区分 Opus 5.5 与 Sonnet 5，需「Opus 能过 / Sonnet 过不了」的硬题 + 数十次重复，成本较高，本次未做。
- **未测 >10 万 token 的超长上下文**。仅验证到约 2 万字符（≈6k token）未截断。
- **未核对实际扣费金额**。`credit_usage=0.0146` 的单位与汇率未经与账户余额对账，属未验证。
- **未测并发、限流、流式（SSE）行为**。
- **未验证该中转站是否留存或转售请求内容**。技术上必然可见（明文经过），是否留存无法从外部判断。

---

## 6. 建议（供用户决策，未执行）

1. **不信任何界面显示的 token 数**，改为记录「充值金额 / 单位成本能跑多少有效工作」这一唯一可比指标。
2. **换服务商的判断标准**改为「同样一笔钱的有效产出」，而非「模型名是否对得上」。
3. 可复用本次探测脚本，作为更换任何中转站后的验收卡点（见 §7）。
4. 若需降低数据面风险，唯一有效动作是减少经过第三方的内容，而非调整网络配置。

---

## 7. 复现方式（最小骨架）

```bash
KEY=$(python3 -c "import json,os;print(json.load(open(os.path.expanduser('~/.claude/settings.json')))['env']['ANTHROPIC_AUTH_TOKEN'])")
# 1) 模型目录真伪：看所有 created_at 是否同一占位值
curl -s --noproxy '*' -H "Authorization: Bearer $KEY" -H "anthropic-version: 2023-06-01" \
  http://127.0.0.1:8765/v1/models

# 2) 计量真伪：同长度文本，重复 vs 随机，比较 usage 合计
#    见 §3.1；随机串需用不同 seed，重复串用同一短语拼接

# 3) 参数是否被改写：max_tokens=4 时要求写长文，看 output_tokens 是否 >4
# 4) 是否为原生响应：检查 message.id 格式与 usage 是否含 credit_* 字段
```

**注意**：脚本不含任何密钥；密钥一律从 `settings.json` 运行时读取，不落盘、不进 git。

---

## 8. 回滚

本次为只读探测，无代码变更、无配置变更（除 `chmod 600` 一项，属收紧权限，无需回滚）。
若需恢复原权限：`chmod 644 ~/.claude/settings.json`。
