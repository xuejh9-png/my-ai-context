# 2026-11-11 WorkBuddy handoff｜三篇双语洞察文章已上线 yipex.tech

授权：负责人本轮「这两篇都上线官网，直接上线」「还有这篇，三篇一起」（附三张截图），属 D-071 范围。
代码：`xuejh9-png/yipex-website` `main` = `dad1203`（功能提交 `f9f81e5`，施工说明 `dad1203`）。
线上：`deploy-s3.sh --yes` → `s3://pro-aws-hk-yipex-s3/website/assets/site/`，173 个文件，远程对象 174，未 `--prune`。

## 上线清单

| 本仓库目录 | 中文路由 | 英文路由 | 来源 | 封面 |
| --- | --- | --- | --- | --- |
| `articles/2026-11-11-aave-morpho-onchain-credit` | `/zh/resources/blog/aave-morpho-onchain-credit-committed-liquidity/` | 同 slug 英文根路径 | [0]–[11] | Laura Tancredi / Pexels #7078663 |
| `articles/2026-11-11-airwallex-alta-blockchain` | `/zh/resources/blog/airwallex-ceo-alta-blockchain/` | 同 slug 英文根路径 | [1]–[9] | Rahul Gangan / Unsplash `4JC8L1Qizvs` |
| `articles/2026-11-11-ai-defi-payment-trust` | `/zh/resources/blog/ai-code-trust-stablecoin-payment-moats/` | 同 slug 英文根路径 | [1]–[5] | Jo Lin / Unsplash `qQrQcKqLhvs` |

## 验证证据（可复现）

- 正文逐块比对：六种语言版本与已批准 Markdown 的 H2、段落、编辑说明、来源标题/链接/说明逐条全等
  （中/英段落 42/44、56/59、63/68），脚本 `yipex-v7.3/tmp/insights-3-20261111/check-parity.mjs`。
- 构建闸门：`{"files":173,"textFiles":106,"reviewedBinaryFiles":67,"violations":[]}`；全站 `verify-v73`
  `{"passed":true,"pages":64,"localLinks":2890,"viewports":17,"interactions":52,"errors":0}`。
- 浏览器：中英 × 1440/390/360 共 15 组，0 溢出、0 控制台错误、目录锚点全中。
- 线上：六条路由 200；六张图 200 且字节与 SHA-256 与本地一致；sitemap 64 个 `<loc>` 含三篇中英。

## 偏差与未完成（不隐瞒）

1. 空中云汇篇**没有独立 SEO 包**：标题用已批准标题，描述按批准稿导语组织，未新增事实。
2. 空中云汇封面建筑可见招牌字 `KOHINOOR SQUARE`；`06_Cover_Asset_Selection.md` 写的是「无内嵌文字」，实际原图有此楼名。已按指定用图，未改图。
3. AI 信任篇封面屏幕含第三方图形标识（近似 Meta 标记）；`11_Cover_Visual_Selection_and_Rights.md` 已标注该风险。该篇 CTA 正文沿用其已批准编辑说明。
4. 三篇均**无独立定点复核回执**；按负责人指令直接上线，不声称 `RE_REVIEWED_PASS`。
5. 未做 Search Console/真实搜索量、社交分享卡平台渲染、CDN 失效（未配分发 ID）。

## 回滚

- 代码：`git revert f9f81e5` 后重建再发布。
- 站点：变更前快照 `.deploy-snapshots/dist-20261111-161456.tar.gz`；
  `deploy-s3.sh --rollback --yes` 会回到 16:16:41 那份（已含本次内容），真正回退需直接指定 16:14:56 快照。
- 已知边界：回滚只覆盖快照内对象，新增 12 个对象留在远端；共用前缀全程未 `--prune`。

## 16:40 追加：按负责人要求删除三处说明块

- 负责人截图指出三篇文末的「编辑说明 / 免责声明 / 来源前言」，原话「删掉」；只删这三块，正文一字未动。
- AI 信任篇的 CTA 正文原本复用同一句编辑说明，已换成与另两篇同形的中性邀约，未新增能力或时效承诺。
- 提交 `yipex-website@ae48de5`（功能 `5014486`），已发布；变更前快照 `dist-20261111-162541.tar.gz`。
- 线上六条页面已确认三句不再出现；正文逐段比对仍全等（备注块按指令为空）。
- 风险记录：这三段原是批准稿里的合规边界表述，删除后页面不再自带该免责声明；是否在页脚/条款页补回由负责人决定。
## 18:55 追加：删除空中云汇篇正文末尾的招商段

- 负责人截图圈出正文最后一段（「如果企业正在评估跨境稳定币收付款方案…」），原话「这个删掉」；中英各删 1 段，其余正文一字未动。
- 未动页面底部绿色 CTA 卡片（「把目标市场与通道逐项对清楚」+ 提交按钮），它与被删段意思接近但措辞不同，属独立转化区块。
- 段落数：中文 56 → 55，英文 59 → 58，双语仍对等。本篇无 `approvedBodyHash` 锁定，验收脚本只校验路由与 sitemap。
- 提交 `yipex-website@b929ebc`（说明 `e822d80`），已发布；变更前快照 `dist-20261111-185510.tar.gz`。
- 验证：构建 64 页/32 路由、闸门 0 违规；`verify-v73` 全站绿（2,890 链接 / 0 报错）；无头浏览器中英实测该句不存在、CTA 在位；线上两条路由 200 且无该句。
- 遗留：正文与批准 Markdown 不再完全一致（属负责人当面修改）；是否在批准稿标注该段作废由负责人决定，工程不代改批准稿。
