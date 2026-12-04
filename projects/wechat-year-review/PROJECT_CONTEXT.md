# 微信年度回顾项目｜项目上下文
2026-12-04 · 项目代号 ECHO / 回声（暂定） · 项目 slug: wechat-year-review

## 项目定义
为用户本人合法持有、主动导出的微信聊天数据提供本地优先的年度回顾及个人记忆探索。用户不是分析师；核心体验是发现、阅读、探索、收藏、分享自己的年度故事。
负责人 12-04 明确：复用 ChatLab 已有可用逻辑，重点投入前端；有较充裕开发 Token，希望前端达到优秀交互设计网站的水平；年底前形成可用成果，之后可教普通用户制作年度报告。用户已认可三种展示模式和先用模拟数据做可运行原型的方向，委托 ChatGPT 写任务书、Codex 执行。不是授权无限开发、云端读取私人聊天或自动发布。

## 当前目标
- 第一交付物：以合成数据运行的三套可比较视觉原型，覆盖年度首页、年度故事、关系宇宙、记忆博物馆；择优后精修一套。
- 第二交付物：真实本地数据驱动的年度报告与探索体验，优先无云端 AI 可运行；保留原文证据。
- 公开可分发版本目标 2026-12-31（建议目标，不是承诺；先过数据、隐私、可用性门禁）。
- 当前仅文档阶段；产品源码仓库和实际本机工作目录尚未核验。Codex 先核对现存工作区，独立建工作目录；不要把应用源码、数据、密钥混入本私有上下文仓库。公开仓库需另获发布授权。

## 交付文件与阅读顺序
1. 根目录 AGENTS.md、SYNC_PROTOCOL.md；执行 git pull --ff-only 并记录真实 SHA。
2. 本目录 PROJECT_CONTEXT.md、DECISIONS.md、CURRENT_STATUS.md。
3. FRONTEND_TASKBOOK_V1.0.md（主执行入口，阶段、页面、美术与交互）。
4. ANNUAL_REPORT_SPEC_V1.0.md（年度章节、计算口径、证据、数据契约）。
5. ACCEPTANCE_AND_INTEGRATION_V1.0.md（上游复用审计、隐私、测试、验收与回滚）。
6. handoffs/（追加施工记录）。

## 已核实的公开上游
- https://github.com/ChatLab/ChatLab — 官方 GitHub 仓库，AGPL-3.0。
- https://chatlab.fun/cn/ — 本地优先，桌面/CLI，分析与可视化；AI 是离线承诺的例外。
- https://docs.chatlab.fun/standard/chatlab-api — loopback REST API，Bearer token；默认 3110，提供 status/schema/sessions/messages/members/stats/overview/只读 SQL/import/export。
- 上游文档已查阅，实际源码、可复用模块、具体版本、用户导出文件格式、API 性能均未运行验证。
- 外部视觉参考只研究设计原则，不复制品牌、字体许可受限资产、素材或源码。

## 红线
仅自己有权处理的本地导出数据；不开发破解、密钥获取、绕过安全保护、他人账户访问功能。原型、GitHub、日志、截图、云端模型与云浏览器仅合成数据。真实数据本地留存，不得默认外传。AGPL 及依赖许可独立核查，保留归属。年度报告对不完整数据明确标注，关系指标不等于情感亲疏，不做心理诊断。