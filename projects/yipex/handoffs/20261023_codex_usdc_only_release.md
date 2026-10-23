# 2026-10-23 · Codex USDC-only 官网生产交接

任务：[yipex-website #9](https://github.com/xuejh9-png/yipex-website/issues/9)。Context revision pinned `dbdb07bd0faf50655df7c52cb8ba0d150e0d9d97`；源码基线 `189af7b107b3631a159fb82921fe0926533c81cd`，实际生产源码 `622705a1df01c9a0c5978ed9eedbf5205621125a`，V7.3。状态 `PRODUCTION_DEPLOYED / SEARCH_BACKEND_BLOCKED`，保留 Issue Open。

- 已完成：42 HTML、21 源素材清理；50 规范页面保留。USDC 单选、SVG/截图/文章/SEO同步，正文指纹仅按批准口径精确重设。构建与 --no-build 发布均强制公开禁词/位图哈希检查；143 产物，页面当前引用素材使用内容指纹路径，避免7天旧缓存。未改留资/CRM/资金后台/权限/外部App资料，未装依赖。
- 实测：build=50 docs；verify-v73=50 pages/2180 links/17 viewports/52 interactions/errors0；verify-search=50 no-JS pages/1980 links/2来源流/2离线/19通知协议；audit桌面8组合无页面横向溢出；public-content=19拒绝场景；OCR46原始位图无禁词；本地及生产UI各70组合（360/375/390/414/1440×中英×7页）、30单币交互/errors0。
- 发布：2026-10-23 03:57 UTC（发布日志末次写入03:57:30.977 UTC），既有 deploy-s3.sh --yes --no-build 退出0，唯一目标 `s3://pro-aws-hk-yipex-s3/website/assets/site/`，143对象、删除0、无prune。线上143 URL指纹对账，50页面及当前引用素材0失败；搜索HTTP审计136 GET/0失败/20既有别名告警。快照 `.deploy-snapshots/dist-20261023-115557.tar.gz` 来自真实S3，122对象，SHA256 `ddb0f55bd9945819e003cb2f19c8a844d32fab25ec56111489cc2a34d4cdca1d`；旧线上SHA未知。
- 搜索：IndexNow `2026-10-23T03:59:35.508Z` 单次42个实际变更规范URL，HTTP200 submitted=true；indexed=NOT_VERIFIED。Google内置后台绑定/读取超时，Bing导航超时；应用备用读取被安全策略拒绝，未接管Chrome/绕过限制。**本轮Google/Bing Index/Live及后台sitemap未验证**；公开检索仍见旧缓存，不能当后台证据。
- 已知残留：两张旧截图直链 `/assets/product-dashboard-proof-{en,zh}-cropped.png` 仍命中旧CDN，S3源对象下载回读均与新图一致；当前页面已用新路径。CloudFront ListDistributions AccessDenied；公司可精确失效上述两路径，未扩权。历史供应商文章含usdt的slug及归因标识暂留（78次标识引用），canonical/hreflang/sitemap一致；缺流量/排名与真实网关301证据，未盲目改名，不宣称全域所有旧URL消失。
- 跟进：既有 `yipex-ai` ACTIVE，原12小时和2026-10-27收尾期限不变；已追加Issue#9后台只读、旧直链缓存复核，状态无变化安静，不重复IndexNow。真实手机/生产回滚/CRM未测；CI无、独立审查未调用。
- 回滚：代码普通 `git revert 622705a` 后重建验证；生产用既有 `YIPEX_SITE_URL=https://yipex.tech bash scripts/deploy-s3.sh --rollback --yes`，先核对最近快照。回滚保留新增指纹无引用对象，不自动删。

完整命令、正文指纹前后与图片编辑提示词：[官网施工说明](https://github.com/xuejh9-png/yipex-website/blob/main/docs/20261023_HANDOFF.md)；本机证据 `yipex-v7.3/review/issue9/`。结论：官网当前页面可验收，**全量搜索/旧缓存验收未完成**，不得关闭工单。
