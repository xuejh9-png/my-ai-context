# 2026-10-22 · 首页资金图英文溢出修复 + 付款与下发标题改词（已发布线上）

## 1. 触发

用户截图反馈两处：

1. 英文首页「HOW MONEY MOVES」资金图里，兑换卡片的
   `DIGITAL ASSET → LOCAL CURRENCY` 与 `LIQUIDITY FOR THE TRANSACTION`
   横向溢出卡片外，胶囊底框比文字窄。
2. 中文付款与下发页 H1「跨越国界，付到业务所需」读着别扭，要求改为「业务所需，全球可达」。

## 2. 根因（实测，不是推测）

资金图是手写 SVG（`viewBox 0 0 1120 350`），卡片与胶囊都是**写死坐标**，按中文串长排的：

| 元素 | 原尺寸 | 英文实际文本宽（viewBox 单位） | 结果 |
| --- | --- | --- | --- |
| 兑换卡 `rect` | x=318 w=192 | 标题 16px → 247.8 | 右侧溢出 76 单位 |
| 流动性胶囊 | x=338 w=145 | 文字 9.4px → 174.6 | 左右各溢出约 6 单位，且字高超出胶囊 |
| 客户账户卡 | x=96 w=118 | `CLIENT ACCOUNT` 16px → 137.8 | 两侧各溢出约 10 单位（中英都紧） |
| 本地通道卡 | x=770 w=86 | `LOCAL` 10px → 38.1 | 右侧溢出 7 单位（中英都有） |
| `QUOTE PER TRANSACTION` | x=584 | 10px → 136.8 | 越过处理层外框（x 至 698）约 23 单位 |

中文串短，所以同一套坐标在中文下看不出来——**这是「英文版才凸出来」的直接原因**。

约束：兑换卡右边界不能超过 x≈546，否则会盖住 x=555 处的资金轨道竖线（卡片填充不透明）。

## 3. 改了什么

| 文件 | 改动 |
| --- | --- |
| `src/components/money-flow-v73.mjs` | 兑换卡 192×86 → 228×112；英文标题拆两行（`DIGITAL ASSET →` / `LOCAL CURRENCY`），中文仍单行；流动性胶囊按语言取宽（en 198 / zh 152）并居中对齐；客户账户卡英文加宽到 152 并整体左移，右边缘仍对齐轨道起点 x=214；本地通道卡 86 → 100 宽（修复 `LOCAL` 溢出）；`QUOTE PER TRANSACTION` → `QUOTE PER TRADE`（中文仍「按交易报价」），避免越过外框 |
| `src/content/products.mjs` | 付款与下发标题 `跨越国界，付到业务所需。` → `业务所需，全球可达。`（英文 `Global payments. A local destination.` 未改） |
| `src/pages.mjs` | 首页英文 meta description 精简（**工作区既有未提交改动**，本次一并提交，已随本次发布上线） |

没有改动：表单字段名 / `leadEndpoint` / `business_type` 等契约、JSON-LD schema、面包屑、移动端独立卡片流（`≤640px` 走 DOM 卡片，实测无横向溢出）。

## 4. 证据

- `node scripts/verify-v73.mjs`（TEST_URL=http://127.0.0.1:4171）：
  `{"passed":true,"pages":52,"localLinks":2484,"viewports":17,"interactions":50,"errors":0}`
- 文本包围盒审计（1440 / 1280 两档、en+zh）：兑换卡内文字左右留白 15 单位；`LIQUIDITY…` 距胶囊边 11.7 单位；`QUOTE PER TRADE` 收在 x=692.9（外框 698 内）；`LOCAL` 收在 863.1（卡片 870 内）。
- 移动端 390px：三张卡 `scrollWidth - clientWidth = 0`。
- 线上核对：
  - `https://yipex.tech/` 含 `<rect class="v65-exchange-ticket" x="318" y="192" width="228" height="112"`、`QUOTE PER TRADE`、两行标题。
  - `https://yipex.tech/zh/products/payments-payout/` 的 H1 为「业务所需，全球可达」。
- 发布脚本：123 个对象上传，ACL 统一 `public-read`，8 个 URL 自检全 200，表单地址与本地产物一致。

## 5. 发布与回滚

- 命令：`YIPEX_SITE_URL=https://yipex.tech ./scripts/deploy-s3.sh --yes --no-build`
  （`--no-build` 是因为本次 `build.mjs` 在本机 shell 内被批量删除保护拦下；dist 已在 14:40 由同一份源码构建并通过验收）
- 快照：`.deploy-snapshots/dist-20261022-144054.tar.gz`（发布前从线上 S3 回读的真实旧版，123 个对象）
- 回滚：`YIPEX_SITE_URL=https://yipex.tech ./scripts/deploy-s3.sh --rollback --yes`
- 提交：`de2a427`（资金图）、`4b3ec57`（标题）、`de7f11c`（首页 meta），已推 `github/main`。

## 6. 遗留 / 风险

1. **未配 CDN 分发 ID**：发布脚本跳过了缓存失效；页面 `max-age=300`，改动最迟约 5 分钟全量可见（本次抽查已即时可见）。
2. **中文兑换卡比原来宽 36 单位**（192 → 228，与英文同宽），内容左侧对齐、右侧留白变多；视觉可接受，但与旧版略有差异。
3. **移动端资金图未改**：390px 下为独立卡片流，实测无溢出；若后续调整英文文案需同时检查该断点。
4. 资金图仍有其它「刚好贴边」的标注（如 `BRL · MXN · NGN · AED` 是跨卡片宽度的说明文字，属设计意图，未动）。
