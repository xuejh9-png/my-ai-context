# YiPex Issue #5：普通搜索与 AI 搜索验收续报（2026-10-20）

状态：**技术入口检查 VERIFIED；搜索结果更新 / AI 引用结果 PENDING**。Issue #5 与 #2 保持 Open，不把“提交成功”写成新版正式索引全面替换。

## 范围与版本

- 负责人授权在独立内置浏览器继续，检查后自主完成搜索与 AI 搜索技术准备，并上传记录；不再占用负责人日常 Chrome。
- Website HEAD：`cbde750c78268cd8b48ba62cd9f72e19306c6ff7`（干净 main）；生产代码 merge：`351b1590c85f1c9ed0037bff2a082b0d6965f35a`。
- Context revision pinned：`b7335db932fc76136bb46d77f6f0c06f9a299813`，已 `git pull --ff-only`；与上次读取版本相比仅新增本任务 handoff，无规则/决策改动。
- 本续验只新增 `review/issue5/` 证据、更新工作区 `CURRENT_TASK.md`、上传本交接与结果矩阵。未改官网源码/批准正文/视觉/CRM/表单接口/数据库/IAM/生产网关；未重新部署、未回滚。ROUTINE / REVIEW_OPTIONAL；本轮无独立 Agent 审查，不冒充独立审查。

## 已独立验证

1. `python3 review/issue5/ai-readiness-audit.py`：52 个规范页面 + 28 个模拟爬虫请求 + 6 个下线/未知路径 + robots/sitemap，共 88 个公开 HTTP 请求，全部无网络重试，检查 failures=0。
2. 52/52 页面直接 200、HTML MIME、自指 canonical、OG URL、双语 hreflang 三组且互相对应、标题/描述/H1、静态正文、无索引/摘要禁止指令；52/52 SHA-256 与本地发布产物一致；页面内链 index.html=0；从中英首页沿标准 a href 可到达52/52，无孤页。
3. robots 为 `User-agent: * / Allow: /`，包含正确 sitemap。Googlebot、bingbot、OAI-SearchBot、ChatGPT-User 对所有规范 URL 均允许；4类模拟 UA × 7 代表入口均200，正文哈希与普通访问一致。**这不是实际爬虫来源 IP/WAF 或平台 Live 验收。**
4. 本地结构化数据一致性检查（源文件与线上哈希一致）：52页，18个文章节点、86个FAQ项的标题/问答与可见正文对应，规范地址一致，0失败。检查不对业务事实新增背书，不保证富结果。
5. 6个旧前缀、/en/、已下线文章与未知地址均真实404；纠正早期发布记录中的“软404”概括，本轮未复现。非规范入口直接200仍是已知后续项，未实施网关301。
6. 描述长度16条启发式诊断（包括英文首页194字符）；语言/展示像素口径不同，保留诊断，未改批准文案或当作索引阻断。

## 搜索平台实际结果

### Google Search Console

- 内置会话已直接读到登录后的后台。重新提交现有 `/sitemap.xml`，界面确认成功；随后已处理为 **2026-10-20 读取成功、发现52页**。
- `/`、`/zh/`、风控材料文章EN/ZH均显示已收录；规范地址正确。历史抓取时间分别为10月16日11:22:20、10月16日11:22:21、10月20日11:21:55、10月20日13:00:09（平台原样显示，后两者仍早于17:32生产发布）。
- 4 URL 实时测试均显示可编入索引。首页早前18:41完成；中文首页19:22、英文文章19:24、中文文章19:37。
- 英文文章“查看被测试的网页”实际返回当前标题、目录式内链，`href` 中 index.html=0，证明**Google 本轮实时抓取已读到发布后的链接版本**；渲染后HTML不做源码逐字哈希一致断言。
- 首页早前已请求更新，本轮未重复；中文首页与文章中英文均取得“已请求编入索引 / 已将网址添加到优先抓取队列中”确认。
- 中文文章历史索引的 sitemap 字段显示“临时处理错误”；保留该提示。同时当前整站 sitemap 已成功读取52页、该文 Live 已通过，不能把历史字段提示扩大为当前整站不可索引。

### Bing Webmaster Tools

- 内置会话已直接确认登录。sitemap **10/20抓取、Success、52 URL、错误0/警告0**，已读取当前版本。
- `/`与`/zh/`已收录，历史抓取分别早于今日发布；最新风控材料文章EN/ZH为**20 Oct已发现但未抓取**，不能写成已收录。
- `/?from=AppAgg.com`仍独立收录，最近抓取 **30 Sept 2026 at 06:31**，历史诊断为描述缺失/无标记；当前公开响应却与新版首页同hash、canonical指向根首页。因此旧缓存持续展示有明确陈旧抓取证据；无法证明这就是全部原因。其“已索引HTML”查看器打开后为空，正文读取 NOT_VERIFIED。
- 5 URL 的 Live 检查均返回相同平台通用错误；首页早前另重试1次。页面控制可正常返回，因此不是所有失败都可归为工具超时；也不能据此认定站点对实际 Bingbot 返回错误。页面控制台未提供更具体错误。原因仍未知。
- 两篇文章通过 URL Inspection 单次定向请求，取得 `Indexing requested.`；提交历史分别19:31、19:41。
- 三个首页入口表单首次未出现确认，后用键盘再次触发；最终今日提交数8、额度92，表明2篇文章之外3个首页入口有重复尝试。**如实记录执行失误，停止继续重试。** 历史表可确认4个唯一网址：中文首页、旧参数首页、两篇文章。英文根首页未出现在历史表，手工提交接受状态仍 NOT_CONFIRMED；不能把8次尝试当作8个不同网址或5项全部确认。
- 本轮未重复发送IndexNow；此前08:07Z的5URL通知HTTP200仍保留为历史“已接收通知”，不作为重新收录证据。

## AI 搜索与真实结果边界

- 公开 `YiPex` 品牌查询能找到 `yipex.tech`，但检索工具仍返回旧缓存标题；直接打开官网的外部检索工具本日已读到新版企业级稳定币支付标题/正文。**品牌可发现，不等于旧摘要全面消失。**
- Bing AI Performance（Microsoft Copilots and Partners），窗口2026-07-20至10-19：Total Citations=0、Avg. Cited Pages=0、查询无数据。该窗口不包含今天发布，不能用它评估本次效果，也不能代表所有AI产品的全部引用。
- ChatGPT搜索已检查OAI-SearchBot访问资格，但未取得ChatGPT产品中实际引用新版的独立证据。训练爬虫GPTBot与搜索爬虫OAI-SearchBot用途不同，不把训练访问当作搜索收录。
- [Google AI 搜索官方要求](https://developers.google.com/search/docs/appearance/ai-features)：沿用抓取/索引/摘要资格等SEO要求，无额外专用AI文件或特殊schema保证曝光；本轮未为了“AI优化”创建llms.txt或改写批准内容。
- [OpenAI 搜索爬虫说明](https://developers.openai.com/api/docs/bots)、[Bing 站长准则](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a)、[Bing AI 统计定义](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c)均区分可访问/索引资格与实际检索、引用结果。本站技术检查通过不能保证排名或每个AI一定引用。

## 工具与安全

内置读写有时30–40秒才返回，原15–20秒限时会提前中断；采用单步、最长50–55秒的有界操作后能持续完成，仍有间歇超时。曾记录IAB缺失路由，不能宣称底层故障已修复。未回到日常Chrome，未绕过本机应用控制安全限制，未读凭据/会话token，未改权限。

回滚只复验了旧快照与无--yes预览：归档SHA256 `d1218cbc9a3e54b294c33c91ced36f4f086768398211ce5d93c71bd1aed2ac6e`，123文件可读，PLANNED / SHA256_VERIFIED；真实生产回滚没有执行，不为搜索等待期制造生产变更。

## 遗留与关闭条件

- **未验证**：Bing Live成功及其失败原因；根首页本轮手工请求接受；正式索引采用新版内容、旧参数摘要替换；实际AI引用/增长；生产回滚实操。
- **已知后续项**：重复入口200，网关301尚未实施（Issue #2）；Meta Description长度诊断；中文文章历史sitemap字段临时错误待平台刷新。
- **可观察平台延迟**：Bing代表新文已发现未抓取。不能把“等时间”当成已通过，也不通过继续重复提交来伪造进度。
- 关闭搜索结果验收需后续取得发布后正式索引抓取证据/旧摘要变化；Bing Live成功或获取受权现网访问日志以明确原因；AI实际引用单独按平台可用数据验收。当前保留任务开放，不宣称整个目标已达成。

## 磁盘证据与复现

正式源码仍为原仓库，未建立平行项目。原始证据位于 `yipex-v7.3/review/issue5/`（gitignored）：

- `ai-readiness-audit.py`、`ai-readiness-20261020.json`：可复跑上述88请求，记录UTC/状态/MIME/hash/规则/链接/告警。
- `schema-visible-consistency-20261020.json`：52页/18文章/86问答，一致性结果。
- `platform-matrix-20261020.json`：逐URL平台结果与52页hash。
- `gsc-sitemap-resubmitted-20261020.png`、`gsc-sitemap-success52-20261020.png`、`bing-sitemap-success52-20261020.png`。
- `gsc-zh-*-20261020.txt/png`、`gsc-en-article-*-20261020.txt/png`、`gsc-en-article-live-html-20261020.txt`。
- `bing-zh-index-20261020.txt`、`bing-*-article-*-20261020.txt/png`、`bing-parameter-index-20261020.txt`、`bing-submission-history-20261020.txt/png`、`bing-ai-performance-20261020.txt/png`。
- `evidence-manifest-20261020.json`提供证据字节数与SHA256。上传为本交接及不含账号/凭据的结构化结果矩阵，截图原件留在本机；未声称二进制截图已上传GitHub。
