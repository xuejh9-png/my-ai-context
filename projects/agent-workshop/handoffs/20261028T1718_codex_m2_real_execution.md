# Agent Studio M2 — 真实主控与单执行器闭环

任务：原 Issue https://github.com/xuejh9-png/my-ai-context/issues/10 ，遵循 AW-D-006 / PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_1。

## 追溯

- Context revision pinned：`0174a45860d81467270168860a546d1dc7acecc4`；本机 `/tmp/my-ai-context` 先 status / pull --ff-only，完成前再次拉取 Already up to date。
- 工程：private `xuejh9-png/agent-workshop-cn`，本机 `/Users/c0437/Desktop/agent-studio-v01`，branch main。
- 修改前：`513ba99538675222d33559091711bcc4846abe62`，干净工作树，pull --ff-only 已完成。
- 最终被测实现：`5816b185ecf013377f7cabcfd851a69b06f59606`。
- 源码＋证据推送 HEAD：`c4bd71058a4ab8fe6014db78351bd4ffa5644fc8`（最终证据提交不改实现）。
- 独立安全复核：Schrodinger 子 Agent，只读源代码/隔离测试，不调用模型、不读取凭据、不继承产品内执行会话；最终确认5816b18无扩大授权，独立21项测试通过，可在应用内测试工作区人工验收。
- 状态：**M2首条真实闭环 READY_FOR_REVIEW，未代表完整产品或M3/M4/M5通过**；NOT_DEPLOYED（只有本机loopback）。

## 已实际完成

保留M1已通过视觉，默认界面替换DEMO，临时标识改为可替换自制几何图形，不起新名字。主控通过真实Codex CLI一次回复短问题；需要文件时由主控结构化决定delegate，才启动受限文件执行器。手动选Codex可覆盖自动安排；输入框型号真实传入 `-m`，强度与各自默认配置分开保存。未接入的Claude/WorkBuddy不可选，没有静默回退。

候选目录来自真实App Server `model/list`，仅已完成连接测试的Luna/Terra可选。设置中心真实保存主控/执行具体型号和强度、调用次数上限；用量来自CLI事件，扣费金额与上游实际型号均未知，明确显示。

SQLite保存运行、错误、事件、会话、用量和文件证据；刷新读取服务端。停止终止真实进程组；重启标中断，不自动重复写入。不假称原生会话恢复。

项目知识/附件支持真实UTF-8 md/txt，每份256KB，仅上传至应用内独立工作空间。CLI只挂自有MCP list/read/write，关闭Shell/应用/插件/浏览器/Hooks/子Agent等；写授权只属于本次，禁止覆盖/删除/越界，不接触业务目录。模型权限检查不能扩大后端权限。

## 真实证据

详见工程 `evidence/m2/VERIFICATION.md`、`live-runs.json`、`artifact-proof.json`、`cancel-proof.json`、`SECURITY_REVIEW.md` 和12张实际浏览器截图。

- 本机Codex CLI `0.165.0-alpha.1.2`，`codex login status`：Logged in using ChatGPT。Luna真实连接10.8s、Terra9.6s。没有读取/复制凭据、没有更改用户config。
- 实测默认WebSocket超时，子进程用临时 `studio_https` provider 保留官方身份、强制HTTPS后恢复；不改变指定模型。
- GUI“你是谁”→Luna自然中文，1次主控请求，无文件/三步卡（run 01ca08707062417faf6b6e590aafef8e）。
- GUI Codex/Terra读requirements.md→工具read_file真实事件和258字节文件审计（run dadc29a532e4428d838b1d38dc589914）；再选Codex/Luna生成summary.md，有真实读写与用量。没有只改下拉文案。
- 主控自动分流文件请求→1次主控＋1次真实执行器（2次请求），有delegate决策和read审计；完整记录在live-runs.json。
- 最终5816b18上GUI勾本次写权限→run cc6936218d5c4964a5f1c1744c219efb 实际创建summary-final.md，162字节，SHA256 `926950b7ae7ec041060b059f230db087c15fad568f6186e12cb030f7b3f8486d`；GUI可预览真实内容。
- GUI停止run 22dcebe3089341919186b35de8fb81ef，原PID52089已不存在（ps exit1），后台cancelled，刷新记录仍在。
- `python3 -m unittest discover -s tests -v`：Ran21 / OK；`node --check app.js`、`python3 -m py_compile ...`、`git diff --check`：exit0。测试替身用于状态/参数，不冒充真实模型；文件边界实文件测试。
- HTTP缺令牌/跨Origin为403，越界/覆盖/未知型号/未接入执行器为400。安全独审原三项问题修复后复测通过：祖先符号链接越界、取消遗留子进程、取消产物证据丢失。
- 首次最终写入复验曾发生“后端已授权，模型未获明确说明”的真实失败，记录817ad...保留。5816b18修正权限传递并重跑成功；未隐藏失败/未以回复结束冒充文件已生成。
- 1440/1024/768/375浅深色实际渲染；后三断点scrollWidth==clientWidth；浏览器error/warn []。

最早问答/手动读取分别在94c775c开发过程中验证；0391305权限修复后重跑自动文件链、取消；5816b18最终源码重跑文件写入/预览、21测试、设置与多屏。各次范围在工程VERIFICATION逐项记录，不把未测SHA假装全部跑过。

## 未完成

未验证/未实现：Claude/WorkBuddy适配、跨Harness、独立产品审核新会话、外部目录绑定、PDF/DOCX、知识删除/索引、金额硬预算、真实额度耗尽/登出/网络续跑、全部读屏/多标签并发。actualModel UNKNOWN；能证明明确CLI参数与成功会话，不能证明服务方内部路由真伪。取消调用消耗可能未知，不当0。CI NOT VERIFIED。

待确认：负责人对本机真实流程功能验收（视觉沿用已批准M1）。建议下一阶段按规范补完整M3，再M4，而不是扩展演示按钮。

已知限制：单Codex、应用内文本、只新建文件。小任务存在CLI基础上下文开销，费用未核到账单。停止不自动回滚；服务重启不续跑旧进程。

## 如何继续/回滚

运行 `cd /Users/c0437/Desktop/agent-studio-v01 && python3 server.py`；http://127.0.0.1:8891 。当前保持本机运行；设置默认主控/执行均Luna low，输入框可改，具体测试配置见证据。

私人运行记录/文件在 `.studio/`，已gitignore，禁止上传；源码和自造测试证据在工程仓库，不进Context Hub。未修改YiPex/Investment OS或用户模型全局配置。

回滚前在本机安全备份 `.studio/`；共享源码按逆序普通 `git revert 5816b18 8677ef0 0391305 94c775c`（证据提交可保留），测试后普通推送。旧M1不能读取新SQLite记录但不会删除其数据。Context本轮只新增本handoff及追加状态补充，可针对对应提交revert，不强推。
