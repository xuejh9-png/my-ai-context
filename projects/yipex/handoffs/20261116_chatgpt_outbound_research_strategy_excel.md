# 2026-11-16｜YiPex 海外线上主动获客双线战略与17家候选企业执行表

- **状态**：DOCUMENTED / DELIVERED_ARTIFACT；获客业务结果与官网转化链路：NOT VERIFIED。
- **用户任务**：① 把当天线上增长触达战略整理为有案例/链接的 GitHub 文档；② 整理上一轮 17 家企业 + 个性化英文/葡语邮件 + LinkedIn 私信 + 分发路径为 Excel。
- **Context revision pinned（本任务开工读到）**：`60a7dc79c07270e032b7d17be073bd45705d01aa`；通过 GitHub API 只读项目 PROJECT_CONTEXT、DECISIONS、CURRENT_STATUS、X PLAYBOOK、SYNC_PROTOCOL；**未通过本机 git pull**，不声明本地工作树状态。
- **策略文档提交**：`509aca4b0beba903094c0c3ff67fa0165e99e475`
- **文件**：[YIPEX_ONLINE_OUTBOUND_COLD_START_PLAYBOOK_20261116_V1.0.md](../YIPEX_ONLINE_OUTBOUND_COLD_START_PLAYBOOK_20261116_V1.0.md)
- **文档状态**：PILOT STRATEGY / PROPOSED。内容包括线上 outbound + inbound 双线、8 个海外公开案例、安哥拉宏观摩擦证据、ICP、渠道选择、个性化邮件结构、英文官网与 UTM、14 天试验、指标、失败树与边界。
- **Excel 文件名**：`YiPex_线上获客_17家客户个性化触达执行表_20261116.xlsx`（仅当前会话下载；**未上传 GitHub**）。6 个工作表：总览与行动、候选企业17家、个性化邮件与私信、触达记录、海外案例与来源、执行说明。涵盖 17 家公开公司、原始证据 URL、触达优先级、英文邮件与 LinkedIn 文案，部分安哥拉企业附葡语首封，提供单独 UTM、跟进文案和状态回填。
- **为何 Excel 不上 GitHub**：包含候选企业公开联系方式；项目规则要求线索真身不进入代码仓库，避免错误传播和授权外共享。CRM 未写入，未发送邮件或私信。
- **实际检查**：
  1. GitHub API `create_file` 返回提交 `509aca...`，随后 `fetch_file` 回读标题/核心段落，`main` ref 指向同一 SHA。
  2. Excel `artifact_tool.inspect`：17 家记录、优先核验 5 家、待复核 17 家、已发送 0、有效 Lead 0；扫描 `#REF!/#DIV/0!/#VALUE!/#NAME?/#N/A` 未匹配错误。
  3. 截至本任务，未运行实际浏览器最终英文官网表单提交到飞书/CRM；未执行 SMTP 邮件送达测试、LinkedIn 消息发送、WhatsApp 消息或公司级支付通道审核。
- **未完成 / 待确认**：
  - 联系方式刷新：MAINSOL 邮箱曾有冲突，旧 CEO 报道本轮无法直接抓取；部分候选企业官网在本轮公开抓取中缓存未命中，不能当作已重验。
  - 目标页面：GitHub 英文根路径与公开搜索抓取仍见旧缓存/旧 App 文案，正式发送前要用真实浏览器确认 `https://yipex.tech/`，避免引入错误声明。
  - UTM：当前官网 CRM 来源逻辑主要识别 x/wechat，其它归为官网留咨；`outbound_email` 不保证 CRM 直接归因。首期用 Excel 手动关联账号。
  - 产品能力：当前批准的官网公开币种口径 USDC-only；目的地及资金起点等需产品/合规核实，不对外承诺 AOA 入金或绕过当地外汇规则。
  - 法律/发送规则：按目标地区及公司政策确认 B2B 外联规则；含退订/停联处理。不得自动批量 LinkedIn 私信。
- **研发范围**：无业务代码修改，无部署，NOT_DEPLOYED；未生成新长期政策、未覆盖现有官网或 CRM 决策。
- **后续建议**：人工核查前 5 个联系渠道和官网英文表单；审阅英文/葡语文案；分批少量发送，获取第一批真实回复；有回复后基于资金起点/付款目的地/实际困难判断继续。
- **回滚**：如不再需要该战略草案，经负责人确认后，对文档引入的 Git 提交进行普通 `git revert 509aca4b0beba903094c0c3ff67fa0165e99e475`；不能强推或覆盖历史。Excel 为独立会话文件，不影响生产。
