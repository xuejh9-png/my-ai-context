# YiPex 必应专项复核：登录正常，首页查询仍失败，中文文章 Live 再次成功

- 完成记录 UTC：2026-10-21T03:14:30.982819+00:00；截图/界面时间按平台原样保留。
- Context revision pinned：`3d663a13f1405090eb3bdf3fba3a50685598ea59`，本轮 `git pull --ff-only` 为 Already up to date。
- 官网 main/source：`cbde750c78268cd8b48ba62cd9f72e19306c6ff7`，`git status --short` 无输出；生产代码 SHA 沿用发布证据 `351b1590c85f1c9ed0037bff2a082b0d6965f35a`，本轮未发布。
- 风险 ROUTINE / REVIEW_OPTIONAL；只读平台复核，无新增 Agent。无源码变更，不跑无关构建/测试；CI 未验证。

## 本轮实际结果

1. **登录 VERIFIED**：负责人确认后台仍在；随后独立内置会话直接截图和 DOM 均读到登录后的 YiPex URL Inspection，并成功执行查询。没有退出/重新登录，也没有接管日常 Chrome。
2. **浏览器控制可用，但底层超时未根治**：改用已选浏览器的直接标签绑定，独立执行截图、DOM、fill、click，成功读取。截图约40秒、若干动作约30秒，亦有低于1秒返回。不能把本次恢复归因为重新登录或某个单一工具改动；仅确认当前可操作。
3. **首页正式索引查询仍报错**：对 `https://yipex.tech/` 单次 Inspect，等待平台处理后返回 `Error encountered while inspecting URL`，没有具体 HTTP 失败原因。页面下方残留的 9月30日旧参数网址卡片已排除；不把它归给首页，不据此声称首页被取消索引。本轮未有效进入首页 Live。
4. **中文风控文章正式索引状态未变**：`https://yipex.tech/zh/resources/guides/stablecoin-payin-risk-review-background-audit-materials/` 查询成功，仍显示 `Discovered but not crawled`、20 Oct 2026 已发现。
5. **同一文章 Live 本轮再次 PASS**：界面 `Tested on Today at 11:10`，`URL can be indexed by Bing`、`No SEO/GEO issues found`、2种标记。查看 Tested page 实际得到 HTTP200、text/html;charset=utf-8、Date `Wed, 21 Oct 2026 03:09:34 GMT`、Last-Modified `Tue, 20 Oct 2026 09:32:04 GMT`、CloudFront Hit、Age29；HTML新版中文标题、规范地址自指、index.html href=0。正文没有修改。
6. 页面 console warn/error 读取为空，没有获得可解释首页查询错误的日志。不把空控制台等同没有平台故障。

## 结论与遗留

- VERIFIED：登录保持；内置控制当前可用；Bing 对一篇新版页面实际抓取再次成功。
- **未验证**：首页查询错误根因；首页新版正式抓取；旧参数摘要更新；其余网址 Live 全面恢复。既可能涉及检查服务，也可能有请求路径/网络/站点入口差异，当前证据不足以归因。需要将失败查询时间与网站入口日志对应后判断；本轮未取得 APISIX/CloudFront 访问日志，不伪称已排除实际爬虫IP差异。
- **已确认待完成**：中文文章仍未正式抓取/收录。Live可抓取和正式索引分别记录；不能以本轮Live通过宣布已收录。
- **待业务确认**：无新增。其余平台指标（sitemap52、Bing AI引用0、旧参数抓取日期等）本轮未重新检查，沿用08时轮次日期，不标记为本轮新结果。
- 操作计数：索引请求0、IndexNow0、全站HTTP审计0、生产/权限/源码/CRM变更0。未点 Re-try 或 Request indexing。每个测试只执行1次；不是重发同批收录通知。
- Google前轮已验收事实保留，不重复测试；Issue #5/#2保持Open，`yipex-ai`继续原有每12小时、最多至10月27日的只读跟进。本次登录疑问已澄清，无需负责人重新登录。
- 回滚：本轮无业务或生产变更，无需生产回滚；记录追加留档，不删除历史证据。

## 本机证据（未将原始HTML/截图上传公网）

- `bing-diagnostic-20261021T0305-evidence.json`：37954 bytes，SHA256 `3f811260d3bd7ee9821a8e3a2ee60f70a3e694646691d6e3fbd36c19963d796f`。
- `bing-diagnostic-20261021T0305-root-error.png`：29420 bytes，SHA256 `855f8e8908969d0d586dd4f92941142d64a16079b91ae868fac44308fbf170fa`。
- `bing-diagnostic-20261021T0305-control-result.png`：33596 bytes，SHA256 `4eb6510444bb0945f2bccd6adbf7a6fdfbb92a011cf9f397718561e9d6c4b044`。

以上文件均实际读取校验；HTML完整结果留本机，仅此精简报告同步至私有Context Hub与Issue评论。
