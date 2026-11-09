# 飞书机器人：菜单直发报价单 PDF（2026-11-09）

**代码**：`yipex-website` 分支 `feat/ai-crm-voice-intake`，提交 `61355ec`（已推）。
**性质**：把「按钮/菜单/发文件」这条路真正跑通，**不是** Issue #14 的报价业务功能。

## 一、开工时的真实状态（实测，不是推断）

1. 卡片按钮在飞书里点不动 —— 本地长连接助手 `scripts/lark-ws-agent.mjs` **没在运行**，
   且它自己实现了一套消息/菜单处理，与 `lead-endpoint.mjs` 不是同一份逻辑；
   11-08 上线的语音/文字预填卡在这条链路上**从未被触发**。
2. `feishu-media.mjs`（上传/发文件）与 `quote-render.mjs`（排版/打印）都在仓库里，
   但没有任何地方把它们串起来，生产上等于不存在。
3. 飞书应用具备 `im:resource:upload`（11-08 已实测），发文件不需要再申请权限。

## 二、改了什么

| 文件 | 改动 |
| --- | --- |
| `scripts/lark-ws-agent.mjs` | 删掉自带实现；菜单 / 消息 / 按钮**全部**交给 `handleCardCallback()`。新增 `NOTIFY_FORBIDDEN_CHATS` 传参。 |
| `scripts/serverless/quote-delivery.mjs`（新） | 算钱 → 排版 → 打印 A4 → 上传 → 发送一条龙；每步失败给中文原因；禁发会话硬拦。 |
| `scripts/serverless/quote-delivery-selftest.mjs`（新） | 43 项：顺序、失败提示、禁发、BLOCKED 不出文件、菜单事件路由。 |
| `scripts/serverless/lead-endpoint.mjs` | 菜单事件 `quote_file`/`send_quote`/`send_file` → 回一句「正在生成」→ 直发 PDF（15 秒防连点）；同名卡片按钮保留（先回执后干活）。 |
| `package.json` | `quote:test` 并入 `npm test`。 |
| `常驻安装 飞书按钮助手.command` | 装之前先杀掉手动启动的那份，避免两条长连接分食事件。 |

## 三、证据

- `npm test`：172 + 90 + 71 + 29 + 44 + 43 = **449 通过 / 0 失败**（基线 406）。
- 真发文件：`message_id=om_x100b6022e86c1cc8cfe9a0d1babc9b7`，1.0 MB，1 页 A4（594.96×841.92pt）。
- 菜单路径模拟：受理 22 ms → `message_id=om_x100b6022f7e37cb8b0915f925e8cbcf`。
- 卡片按钮路径模拟：回执 29 ms（上限 3 秒）→ `message_id=om_x100b6022e1a0f0b4cfb435afa531824`。

## 四、卡住的地方（需要人做，一次）

1. **菜单项要在飞书开放平台后台加**：应用功能 → 机器人 → 自定义菜单 → 新增，
   名称「发报价单」，动作**推送事件**，事件 ID `quote_file`；保存后**创建版本并发布**。
   只有应用管理员能改，API 不支持。
2. **常驻没装成**：`launchctl bootstrap` 在工具进程域被系统拒绝（最小 plist 复测同样 I/O error）。
   需双击 `yipex-v7.3/常驻安装 飞书按钮助手.command`；当前是会话内拉起的后台进程。

## 五、边界

- 文件内容是**合成演示客户**；未接 CRM 取数、未过审批白名单、未做渠道/代理版 —— 属 Issue #14，未授权。
- 未改 `quote-template.html` 版式；发出去的仍是旧模板，V1.3 视觉定稿尚未接入（负责人原话：先跑通，再做"那个效果"）。

## 六、回滚

`git revert 61355ec`；运行态 `launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/tech.yipex.lark-agent.plist`。
