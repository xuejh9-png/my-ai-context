# 商户站 Google 后台只读诊断 · 2026-10-26

任务：[my-ai-context Issue #9](https://github.com/xuejh9-png/my-ai-context/issues/9)。本记录对应商户站 GSC 诊断，不能与营销官网仓库的 Issue #9 混用。

状态：**VERIFIED_FINDING / PARTIAL_URL_AUDIT / NO_CODE_CHANGE / NOT_DEPLOYED**。已确认商户抓取异常；剩余逐网址验收未全量完成，工单保持 Open。

## 授权、上下文与访问证据

- 负责人明确执行原任务，并将范围收窄为“仅合法已登录 GSC 后台诊断”；10 月 26 日再次要求继续。
- Context revision pinned（原开工）：`4c96b20b8ed2980b0f667b04cfdb33b2f977f348`；本轮恢复已 `git pull --ff-only` → `Already up to date.`，恢复上下文 `768e8760822f174a20375c12d22ace7356fb030b`，本地与远端一致。原开工至恢复仅增加其他搜索任务 handoff；AGENTS / SYNC_PROTOCOL / 决策等规则未变。
- 已读取根 AGENTS、SYNC_PROTOCOL、YiPex PROJECT_CONTEXT / DECISIONS / CURRENT_STATUS 及工作区任务。没有读取商户源码、服务器、部署、DNS 控制台或商户私有页面。
- 访问仅使用 Codex 内置浏览器的已登录 GSC，会话能够读取域名资源及网址检查；**不是 GSC login unavailable**。未请求索引、未验证修正、未移除网址、未重抓 robots、未修改资源/权限/地图。
- 本次可发布文件仅本 handoff；本地另追加 CURRENT_TASK。无源码测试/构建/部署；不以代码仓库 SHA 代替线上版本。
- 后台证据分别来自 10 月 23 日的资源/URL 核查与 10 月 26 日的 robots/商户入口复核。下列历史日期按 GSC 显示原样记录，不假定所有字段时区均已验证。

## 判断与置信程度

**存在需要商户产品研发核对的 Google 抓取问题（GSC 层证据高置信）；具体代码/源站/网络根因证据不足。** 没有证据支持“两套网站因添加 GSC 权限而合并”，也不能由 GSC 单独判断交易可用性或鉴权正确性。

### 已确认：商户所在 app 子域的 robots 获取异常

1. **10 月 26 日 11:00:49，GSC“测试实际网址”**检查 `https://app.yipex.tech/merchant/`：显示“网址无法编入 Google 索引”“发生网站级问题”，抓取失败原因是 **“Robots.txt 无法访问”**；是否允许抓取显示“是”，但是否允许索引及声明 canonical 为“不适用”，因此不能据此断言页面 noindex 或 canonical 错误。
2. 同日 GSC 设置 → robots.txt：`https://app.yipex.tech/robots.txt` 显示 **“未提取 - 服务器错误 (5xx)”**，检查时间为 **2026/9/25 13:43**。官网 HTTP/HTTPS robots 均显示“已提取”。
3. 10 月 23 日 18:43:36 的商户入口 Live 也因 robots 无法访问失败；当时 robots 报告显示检查日期 9/23 23:27。本轮页面显示 9/25，保留两个观察值，不把它们拼成持续一月故障的证明。
4. 商户入口正式索引查询（10/23 与本轮）均为“Google 无法识别此网址”，无历史抓取/来源/地图记录。**Live 失败与正式未发现是不同信号**；没有收录不等于访客无法访问。

### 793 / 7 / 99 的实际归属

- 全域资源 `sc-domain:yipex.tech` 覆盖官网及 app 子域。10/23 实读的索引汇总为 99 已收录、800 未收录，上次更新 **10/16**；800 = 793 备用页 + 7 已抓取未收录。
- 同日官网前缀 `https://yipex.tech/` 为 99 / 799，排除 app 子域，相差的 1 条是下述 app 隐私页。两个资源统计重叠，不是“官网/商户各一个资源”。
- **793 备用页：抽取25条可见样本，25/25 hostname为 yipex.tech，均为官网 index.html + 来源/CTA 参数；并非商户路径。** 完成1组深入检查：`/products/super-account/index.html?<参数值已省略>` 抓取成功、允许索引，声明及 Google 所选规范页均为 `https://yipex.tech/products/super-account/`；规范页另行检查为已收录。此样本符合有意去重。其余24条的规范字段尚未逐条完成，**不能宣称793条全部正确**。
- **99 已收录：读取报告可见完整99行，99个唯一URL均属 yipex.tech，app为0。** 分类为资源49、产品22、方案17、关于/联系9、首页2；55条带 index.html、21条带查询参数（有交叉，不能相加）。未在这99条可见样例中发现商户账户/交易路径，**这不是全站安全审计，也不保证Google完整索引无其他URL**。
- GSC 汇总不是实时状态。下列7条中，4条在逐网址检查时已收录；不能把汇总中的“7”直接当作当前7个故障。

| 报告中网址（前6项主机为 yipex.tech） | 报告抓取日期 | 本任务逐网址结果 | 抓取/索引许可/规范 |
| --- | --- | --- | --- |
| /zh/products/exchange/ | 10/17 | 已收录 | 10/17 20:00:53抓取成功；允许；声明自指，Google选自身 |
| /resources/guides/ | 10/17 | 已收录 | 新记录10/20 13:40:57抓取成功；允许；声明自指，Google选自身 |
| /resources/guides/stablecoin-payments-exchange-fiat-payout/ | 10/17 | 已收录 | 10/17 15:49:57抓取成功；允许；声明自指，Google选自身 |
| /products/ | 10/17 | 已收录 | 10/19 14:49:47抓取成功；允许；声明自指，Google选自身 |
| /solutions/global-payroll/ | 10/17 | 已抓取，尚未收录 | 10/17 06:11:29抓取成功；允许；声明自指，Google选自身 |
| /zh/products/stablecoin-pay-in/ | 10/16 | **未验证** | 查询出现GSC“出了点问题，请过几个小时再试”，后续受控重试及10/26补查控制超时；不得套用上一网址结果 |
| app.yipex.tech/platform/login/loginPrivacy | 8/23 | 已抓取，尚未收录 | 8/23 01:39:06抓取成功；允许索引；未声明canonical，Google选自身；来源为Google Play应用页 |

从路径与Google Play引荐看，该地址更符合隐私说明入口；本轮未访问实际内容，未确认是否要求登录或含非公开内容。是否需要搜索收录取决于产品目的。没有声明canonical本身不是已确认缺陷。成功抓取/允许索引来自GSC字段，**本轮没有独立HTTP状态码或源站响应验证**，也未打开商户私有页面。

## 10月13日更新、SEO、DNS与是否可以不处理

- ZIP只含趋势/原因汇总，无URL明细；10/12→10/13数量突变与负责人描述的商户更新仅有时间相关性。已见大量URL属官网，robots历史异常早于10/13，**不能证明商户更新导致此次数量突变**；本任务无部署日志权限，也不索取。
- **DNS：没有支持修改DNS的证据，不建议据此动DNS。** GSC中的robots 5xx/无法访问不足以定位解析、网关、源站或防护哪一层。
- **SEO：先由产品决定哪些app公开页需要搜索发现。** 若商户仅供已有客户登录，登录/账户/控制台不必追求收录；公开隐私页是否需要搜索展示单独决定。正确合并的官网重复参数页无需为了清零报告强行索引。
- 可以暂不追求登录页和隐私页的收录；**不能把“无需收录”当作robots服务异常已经正常**。建议研发核对该抓取入口，按有意的抓取策略返回可解释的结果，而不是意外5xx。不要因此放开商户鉴权；robots/noindex/canonical都不是访问权限控制。

## 最小动作、责任人与验收

| 优先级/证据 | 最小动作 | 负责人 | 验收 |
| --- | --- | --- | --- |
| **P2，GSC运行复现** | 核对app子域robots的5xx/不可访问；检查相关响应与Google抓取通路，具体修复由研发自行定位 | 商户产品协调研发 | GSC robots提取不再报意外5xx；在产品批准的公开代表页做Live，不再因robots不可访问失败。若有意禁止索引，应能显示对应策略而非意外抓取错误 |
| **待产品确认，不直接定为缺陷** | 确认登录页/隐私页是否需要搜索收录 | 商户产品 | 给出公开页与非公开页的目标清单；按目标解释索引结果 |
| **未验证** | 后续在GSC恢复后补查中文收款页及剩余样本规范字段 | 本工单诊断执行方 | 取得对应网址的正式索引结果，实际地址与结果一致 |

未发现可由本轮GSC证据确认的P0/P1或敏感内容暴露；未测试真实账户和资金，不能据此出具安全/业务可用性保证。人工验收可先验本报告的GSC证据和研发核对方向，**不是发布批准或全量诊断结项**。

## 证据、复现与限制

- 后台复现：域名资源 → 设置 → robots.txt；域名资源 → 网址检查 → `https://app.yipex.tech/merchant/` → 测试实际网址。不要点击请求索引、验证修正、移除或robots重抓。
- 原始DOM/可见文字仅存本机 `/tmp/yipex-gsc-issue9-evidence.json`；本报告生成时SHA256：`ef36bb024fcf38c917c1ba6c81d1507e0b68855f90b4d49925b036faa54b1d0e`。本机截图：`/tmp/yipex-gsc-issue9-robots-20261026.png`、`/tmp/yipex-gsc-issue9-merchant-live-20261026.png`。没有上传账户信息、原始查询参数值、客户/交易数据或截图到GitHub。
- **未验证**：其余24/25备用样本的逐条canonical/规范页最新索引、中文收款页最新索引、全部793条、所有已收录页内容、robots的源站原因和具体HTTP响应、鉴权/交易功能、10/13部署变更因果。
- **待确认**：app公开页面的搜索展示目标；是否将P2核对项交商户研发处理。
- **已确认异常**：GSC商户入口Live因robots不可访问失败，robots报告有app 5xx。未据此断言具体代码错误。
- `NO_CODE_CHANGE / NOT_DEPLOYED`；未运行构建/单元测试，属GSC诊断。回滚：无线上变更；仅报告有误时追加更正记录或普通revert本报告提交，不改共享历史。
- 本轮没有独立子Agent审查；只读诊断不冒充源代码独立审查。

## 官方口径核对

[索引报告：备用页与已抓取未收录](https://support.google.com/webmasters/answer/7440203)、[规范化问题排查](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting)、[规范网址方法](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)、[robots状态码处理](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec#handling-http-status-codes)。Google会合并重复页；抓取过不保证收录；robots获取5xx可能影响抓取，但GSC不能单独证明源码/网络根因。

## 25条备用URL样本（参数值省略）

全部来自10/23报告可见25行，抓取日期均显示10/18；编号对应原样本顺序。URL指纹仅用于区分同路径的不同参数组合；仅第5条完成声明/Google规范及规范页索引的完整核对，其余规范字段未验证。

| # | 官网路径 | 原URL指纹（SHA256前12位） |
| --- | --- | --- |
| 1 | /resources/case-studies/index.html | a3c6a36dcd08 |
| 2 | /resources/blog/index.html | 9a2137b65dc4 |
| 3 | /resources/guides/cross-border-multi-country-mass-payout-guide/index.html | 9e72fddde423 |
| 4 | /resources/guides/stablecoin-supplier-payments-usdt-usdc-local-fiat/index.html | 5948ffeb2366 |
| 5 | /products/super-account/index.html | 60d086bf32ef |
| 6 | /products/stablecoin-pay-in/index.html | 6d93bd29c898 |
| 7 | /index.html | 26e0c8f57764 |
| 8 | /resources/guides/stablecoin-global-payroll/index.html | 3c398c2140cc |
| 9 | /solutions/import-export/index.html | be63964eb497 |
| 10 | /resources/guides/index.html | 1e00552a45b0 |
| 11 | /zh/products/index.html | 92e3108e797f |
| 12 | /zh/about/index.html | dceb5dd1d405 |
| 13 | /resources/case-studies/index.html | 65c29facd430 |
| 14 | /zh/contact/index.html | 3731f2a0ca83 |
| 15 | /zh/resources/blog/index.html | d60658fdf818 |
| 16 | /contact/index.html | dba87e0336b6 |
| 17 | /solutions/service-trade/index.html | 1dfa83767935 |
| 18 | /solutions/global-payroll/index.html | 7b15cc8ffca4 |
| 19 | /zh/products/stablecoin-pay-in/index.html | cc5aea1bbbbe |
| 20 | /zh/products/index.html | e4e6cb1a6a73 |
| 21 | /about/index.html | b3f3fdf29637 |
| 22 | /zh/solutions/index.html | 9be0cc08c399 |
| 23 | /contact/index.html | b3603d7c1e48 |
| 24 | /index.html | 1a3e96761121 |
| 25 | /zh/contact/index.html | c406e2793825 |

参数键集合：`landing_page`、`source_page`、`product`、`cta_source`、`intent`、`solution`、`source_type`、`source_slug`、`source_title`、`article_source`、`cta_position`、`content_type`、`content_slug`。仅记录键名，不发布参数值。
