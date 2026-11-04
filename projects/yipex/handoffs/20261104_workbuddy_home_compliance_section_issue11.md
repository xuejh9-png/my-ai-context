# 2026-11-04 · WorkBuddy：官网首页合规 Section（Issue #11）本地预览交接

## 结论

`SOURCE_CHANGED / BUILT / VERIFIED / FACT_APPROVAL_BLOCKED / NOT_DEPLOYED`

已在独立分支实现 Issue #11 的首页合规模块，**只在本机构建与预览**。负责人本轮明确：「先不着急上线官网，你本地更新拉起给我看我觉得可以了再上线」。因此未上传 S3、未合并 `main`、未动生产。

- 官网仓库：`feat/issue-11-compliance`，提交 `d5d5413`，基线 `main d9876867`。
- 预览稿：Draft PR #12 → https://github.com/xuejh9-png/yipex-website/pull/12
- Issue 状态评论：https://github.com/xuejh9-png/yipex-website/issues/11#issuecomment-6628846597（Issue 保持 Open，由负责人验收后关闭）

## 实现

| 文件 | 改动 |
| --- | --- |
| `src/content/compliance.mjs` | 新增，注册/能力/控制三类内容的唯一数据源，带 `approval: 'FACT_APPROVAL_BLOCKED'` |
| `src/components/home-v73.mjs` | `complianceV73(c)` 替换从未被调用的 `trust(c)`，插在 `networkV73` 与 `finalV73` 之间 |
| `src/styles/v73.css` | 追加 `.v73-compliance` 系列，1200/1000/640 断点 |

未新建并行组件（Issue §4 要求）；未改导航、表单字段、`leadEndpoint`、批准正文指纹、数据库、云权限。

## 事实门禁

未提供即未写，页面显示短横线，未编造编号：

1. 美国 FinCEN 注册法定主体与编号。
2. 加拿大 FINTRAC 注册法定主体、MSB/FMSB 类别与编号。
3. 两条注册的官方登记核对结果与对外口径（负责人 + 合规）。
4. TAX 可公开范围：补文案或整格移除。

补齐只改 `src/content/compliance.mjs`（`entity` / `number` / `capabilities[TAX].state`）。

## 验证（本机实测）

- `node scripts/build.mjs`：50 页 / 25 路由；公开内容检查 143 文件 0 violations（仍仅 USDC）。
- `TEST_URL=http://127.0.0.1:8899 node scripts/verify-v73.mjs`：`{"passed":true,"pages":50,"localLinks":2180,"viewports":17,"interactions":52,"errors":0}`。
- `TEST_URL=http://127.0.0.1:8899 node scripts/audit-v73.mjs`：4 个桌面宽度无横向溢出；本 Section 940(zh)/980(en)px @1440，与相邻 network 864、money 861 同量级。
- headless Chromium：`/` 与 `/zh/` × 1440/1024/414/390/375/360，无溢出、无文字重叠；截图在 `yipex-v7.3/review/compliance-qa-20261104/`（gitignored）。
- `file://` 双击入口 `YiPex_官网_V7.3.html` 已验证跳到 `yipex-v7.3/dist/zh/index.html`、CSS 生效、无脚本报错。

未验证：Safari / Firefox、真实移动设备。未运行 CI（该仓库无 CI）。未使用独立审查方。

## 待负责人决定

1. 对外是否保留「L3」字样（现写作 `COMPLIANCE & RISK LAYER`）。
2. TAX 留不留。
3. 编号补齐后是否加查询日期等时效说明。

## 回滚

`git checkout main` 丢弃分支；已推送则 `git push origin --delete feat/issue-11-compliance` 并关闭 PR。不涉及生产回滚，也没有 S3 快照需要还原。
