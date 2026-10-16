# Handoff — 官网已上线后的自动校验与真实渠道归因验收（2026-10-16）

## 执行背景与权限

- **负责人当前任务**：「为啥官网你不一起验证了？因为我们官网上线了已经啊，并且要验证能不能做好线索的渠道区分」。
- **已确认用户信息**：负责人明确表示官网已上线；**本次未从助手侧取得官网指定文章的真实 HTTP 结果**（外部网页访问失败），不得把「已上线」硬写成外部探测 VERIFIED。
- **执行者**：ChatGPT；已连接 GitHub 与飞书多维表格（只读校验）。未操作 S3、正式官网、X 账号，没有往正式 CRM 新增任何测试记录，也未改动 `yipex-website`。
- **Context 基准**：`my-ai-context` main 在写入前曾读取为 `e2b4a6afb8bf5201ca282e4d786c0d1202b4b011`；`yipex-growth` 当前代码 SHA `a3f534b9f89c802ecb474249b08e0befc884d868`；`yipex-website` 当前源码 SHA `949d2e5ce294905923176d468f5e609e92e078b3`。**未获取任何真实 S3 生产部署 SHA**。
- **依据**：D-014、D-033、D-040、D-053、D-055、D-061、D-064、D-065、D-066，以及 D-201「变体级归因是否补做」仍未定。

## 修复了什么（仅增长工作台源码；未生产部署）

1. **平台页官网状态误报**：原 `DistributionService.platform_view()` 仅传入记录中的 `reachable`，没有执行已有 `platforms.check_homepage()`，所以 `homepage_online=None` 使官网状态停在「待检测」或旧 UI 的「未验证」。现已调用已带 3 分钟缓存的首页真实 HTTP 探测，并明确区分本机网络探测失败与官网未上线。
2. **具体文章自动识别**：进入 `DistributionService.article_detail()` 时，对已有中英批准稿、尚未技术验证的文章，按本篇 slug 构造规范英文链接 `https://yipex.tech/resources/guides/<slug>/`；执行 HTTP200 / 未重定向 / text/html / canonical 与 `og:type=article` 检验（`require_article=True`），成功后更新本篇 metadata，避免要求负责人再手抄文章地址。自动探测失败有明确原因、不默认为首页离线；采用 180 秒每文章缓存。
3. **手工链接校验也收紧**：原仅检验通用 200 现改 `require_article=True`，避免 200 兜底/首页误判为该篇上线。
4. **防错链接**：保存的旧 `official_url` 若与本篇 slug 的规范路径不一致，不会自动采纳为正确文章。
5. `tests/test_distribution.py` 新增 5 个**尚未执行**的离线回归测试，覆盖首页状态调用、文章逐篇核验、伪 200、手动验证、旧路径不匹配。
6. 本次增长源码起止提交：`1f877d5b9ddaa1ec00e2fb6b3c9c29ea9d8a40a3` 至 `a3f534b9f89c802ecb474249b08e0befc884d868`。未升产品版本号。

## 已执行的跨仓库归因检查

从 `yipex-website` 实际源码读取：

- 进入 `?utm_source=x` / `?utm_source=wechat` 的文章，`public/assets/app.js` 的 `readAttribution()` 读取 query；`enhanceLinks()` 把 UTM 附到站内 `index.html` 链接（例如文章跳 contact），`payload()` 发送 `attribution`；
- `scripts/serverless/lead-endpoint.mjs` 的 `buildFields()` 用 `resolveSourceLabel(lead.attribution)` 写入 CRM 单选列「来源」；
- `scripts/serverless/sla-rules.mjs` 的 `resolveSourceLabel()` 映射：无参数 → 官网留咨，x/twitter/tw → X，wechat/weixin/mp 等 → 微信公众号；
- **实际执行的代码级模拟**：用刚读取的 `readAttribution`、`enhanceLinks`、`resolveSourceLabel` 原函数体 + 模拟 DOM/URL，分别构造无 UTM、X、公众号文章 URL，测试站内 `contact/index.html` 链接参数保留与渠道映射。**3 / 3 PASS**。此为原函数体+模拟宿主，不是真实浏览器/生产飞书 POST 测试，不能宣称端到端线上通过；
- 官网仓库既有 `scripts/serverless/sla-selftest.mjs` 包含 A15 渠道映射断言；源码中 `utm_content` 存在于传递参数，但 CRM 单选「来源」**目前只到渠道级**，尚不能从这一个字段识别具体帖子变体，D-201 仍是待决项。

## 飞书生产表真实只读校验（2026-10-16）

使用已连接的飞书多维表格只读接口，检查官网仓库配置所指向的「拜访表 副本」（未披露客户身份/表令牌）：

- `field_list` 接口返回 `code=0`，共 55 字段；
- 「来源」是单选字段，**实际选项已存在**「官网留咨」「X」「微信公众号」（也包括销售自录来源）；「CRM阶段」存在 Lead / MQL / SQL / 商机 / 成交等选项，说明无需创建新的来源字段；
- `record_search` 按来源条件读取：**官网留咨 3 条、X 0 条、微信公众号 0 条**（当次查询结果）。这只是当前记录分布，不代表历史从未成功、不保证刷新后不变；
- **结论**：字段可写性的表结构前提已满足，但尚无 X/公众号来源记录证明真实「官网留资 → CRM写入」已跑通。本次**没有**往正式 CRM 写测试线索，也没有触发主管通知。

## 发现的额外业务风险（未擅自修改 CRM 调度）

在 `yipex-website/scripts/serverless/lead-endpoint.mjs`：
- `listUnassignedLeads()` 的未分配线索兜底扫描筛选 `来源 = 官网留咨`；
- `classifyStages()` 的默认 `scope='website'` 也只筛「官网留咨」，除非显式配置 `CLASSIFY_SCOPE=all`。
- 已分配巡检 `listAssignedLeads()` 不按来源过滤，所以风险集中在**未分配兜底**与**默认 CRM 阶段归类的扫描范围**。这些是源码静态行为，生产部署版本与环境变量尚未核实，不能推断线上一定漏提醒；
- 当前任务只批准核查网站与归因，**未更改上述 CRM 业务调度规则**，避免不经生产回归就修改真实主管通知。

## 下一步：有 Mac 和生产访问权的执行方必须做的端到端测试

1. 安全更新本机增长仓库至已记录的最新提交，保留未提交工作；运行 `python3 -m unittest tests.test_distribution -v` 及已有失败基线集合对比；重打 Mac App。**此处 Python 和 Mac 编译尚未执行**。
2. 实机工作台平台页检查「官网」首页状态与文章详情是两项独立证据；若官网在线但本机探测失败，记录错误与网络环境；对应文章打开后应尝试自动检测规范 URL，验证通过才让 X 带参发布可用。检查具体英文文章标题、正文、404 兜底与 canonical 是否对应。
3. 官网网站请按真实浏览器打开**三种来源**：无 UTM、`?utm_source=x&utm_medium=social&utm_campaign=uat&utm_content=variant-a`、`?utm_source=wechat&utm_medium=social&utm_campaign=uat&utm_content=article-a`。点文章 CTA → Contact，确认 UTM 不丢失；本机开发者工具核对最终提交请求体 `attribution.utm_source`。
4. **受控 CRM 测试需另行确认生产污染/通知方案**：可使用可追踪的「UAT 测试」企业名/内部联系方式，分别由三种来源提交，必须只进行授权的测试；核对服务器返回 `ok=true` 且有真实 `lead_id`、飞书「来源」精确落到官网留咨/X/微信公众号、CRM阶段 Lead、主管分配通知。测试记录需明确标记、核对重复与是否清理，避免污染业务分析。未批准前**不要自动真实提交**。
5. 验证真实服务当前 `CLASSIFY_SCOPE` 与未分配兜底逻辑，先出无副作用 dry-run 对比三来源的待分配覆盖情况；需要更改业务调度则单独代码审查与批准，遵守 D-014。
6. 同步生产官网真正部署 SHA、终端 HTTP 状态、真实浏览器截图、飞书记录字段核对及本机 Python 测试输出；另新建追加式 handoff，不覆盖本文件。

## 验证标签与风险

- **VERIFIED**：GitHub 源码和本次提交存在；只读飞书现有字段选项；3 组原函数归因模拟通过。
- **NOT VERIFIED**：公网文章真实 HTTP/浏览器正文；正式线上服务器使用的准确源码 SHA；真实表单提交到飞书且落源；主管通知是否按三类生效；Python/Swift 本机测试。
- **KNOWN RISK**：未分配兜底和阶段巡检过滤仅官网留咨；渠道级归因不等于文章/变体级归因。
- **NOT DEPLOYED**：本次未操作任何线上官网、S3、CRM 生产设置和 X API。
- **回滚**：如需要撤销增长工作台改动，应检查后续共享提交，在原仓库创建新的 revert 提交后重测；不可强推/覆盖生产、本机内容记录。
