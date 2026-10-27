# 2026-10-27 · 官网搜索验收跟进收尾限制

Context revision pinned：`2ea6bc21033ffcee003746de45c65f288a9e53ac`（`git pull --ff-only origin main` 成功后回读 `PROJECT_CONTEXT.md`、`DECISIONS.md`、`CURRENT_STATUS.md`）。记录时间：2026-10-27 10:50 UTC。源码：官网已发布 `622705a1df01c9a0c5978ed9eedbf5205621125a`；本轮没有源码改动、代码测试或生产动作。

**VERIFIED（历史实测，注明日期）**：Google Search Console 2026-10-26 可读的 sitemap 为成功、10月25日读取、50页。Bing 2026-10-26 可读的根首页 Live URL 测试为可编入索引，HTTP 200，测试 HTML 含 USDC-only 文案；旧 Live 通用错误当次不再复现。生产版 50 规范页与指纹素材已在 2026-10-23 发布交接核实；42 个变更 URL 的 IndexNow 一次通知获 HTTP 200，但不是已收录。

**未验证的目标**：Google 根首页可读的正式存档最后抓取 10月23日00:28:06、Bing 根首页最后抓取 10月22日13:23，均为 USDC 发布前旧版。Bing 旧参数首页最后抓取 10月21日07:28，也早于发布；其存档 HTML、搜索旧摘要替换未读出。英文风控文章在 Google 已收录但最后抓取 10月20日；Bing 中英文文章均为已发现未抓取。Google 中文文章最新状态、中文首页新版正式抓取、品牌结果语言/图标和 AI 引用最新状态未取得证据。Bing AI Performance 可读窗口截止 10月20日、引用0，不能外推新版本或其他 AI 产品。

**本轮平台限制**：10月26日至27日对独立内置浏览器 GSC 标签的只读绑定超时；10月27日未取得任何新的后台结果。没有借用负责人日常 Chrome，也未重发索引请求/IndexNow。旧截图直链仅已验证一个 CDN 节点返回新图；跨节点缓存不明。20 条非规范别名仍 200、网关 301 未完成；供应商文章历史 `usdt-usdc` URL 为兼容暂留。

按原 2026-10-27 截止条件，停止 12 小时自动轮询。官网 Issues #2/#5/#9 继续 Open；不宣称“搜索验收完成”、新版正式索引已更新、旧摘要已替换或 AI 已引用。若后续有新平台证据，沿用现有工单继续。完整本机报告：`yipex-v7.3/review/issue9/search-followup-final-20261027.md`，SHA-256 `dde08fa925bda322af73ba2b5825ea9bdd7d4cf91a62498f7e1ee1b7f109da90`。本轮未修改生产、网关、IAM、数据库、CRM或决策登记册。
