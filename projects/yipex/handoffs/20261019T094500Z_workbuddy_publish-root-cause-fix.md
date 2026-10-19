# Handoff 20261019T094500Z_workbuddy_publish-root-cause-fix

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T09:45:00+00:00
- Status: **VERIFIED（发布链路已修复，本篇中英文已真实上线）**
- Context revision pinned: `my-ai-context` @ `0410aa5`
- Source: `yipex-website` @ `3b02976` · `yipex-growth` @ `3aa67ec`

## 一句话结论

Issue #1 的 P0「中英文页面都打不开」**不是上传失败**，是**发布目标写错了位置**：
脚本传 `s3://pro-aws-hk-yipex-s3/website/`，而 `yipex.tech` 的 APISIX 路由把域名根映射到
`website/assets/site/`。文件传上去了、内容也对，但线上一个字节都不会变。

## 根因证据（可复现，不依赖任何假设）

线上响应与桶内对象逐项对得上，且只对得上 `website/assets/site/`：

| 检查项 | 线上 | `website/assets/site/...` | `website/...`（脚本原目标） |
| --- | --- | --- | --- |
| `/` 的 `x-amz-version-id` | `.e_fCG7vChsa_I92wr1Z1Pi28JkhqNb8` | **同** | `IO_MWnlRzM4_gzaL9T1eg9terM5._4bS` |
| `/sitemap.xml` ETag / 大小 | `724dd238…` / 19395 | **同** | `d39d71bd…` / 20512（含新文章） |
| `/resources/guides/` ETag / 大小 | `4c6969ed…` / 16919 | **同** | `e6fa4987…` / 17744 |
| 本篇中英文页 | **不存在（404）** | 不存在 | 存在（30707 / 27171，与本地 md5 一致） |

- 线上 `last-modified` 全部停在 `2026-10-15 09:32:46/47`，即上一次「整站搬进 `assets/site/`」的时间。
- 旁证：`/website/assets/*` 一直是 403 —— 因为该路径被映射成 `website/assets/site/website/assets/…`，本来就不存在。
- 结论：**10-14 根路由切换后，发布脚本的目标前缀没有跟着改**。此后所有发布都进了
  公司共用静态堆（`website/`），线上一直是 10-15 那一版。

## 本次改动

### `yipex-website` @ `3b02976`

1. `scripts/deploy-s3.sh`
   - 默认前缀 `website` → **`website/assets/site`**（附实测判据注释）。
   - `YIPEX_S3_ACL` 默认 `none` → **`public-read`**；上传后再统一补一次对象权限。
   - 新增 `YIPEX_CHECK_URLS`：发布自检**点名检查本篇中英文 URL**，不再用「首页 200」代表「这篇已上线」。
   - 修掉自检失败时的 `000000` 拼接，单条超时 15s → 30s（本链路偶发 20s+）。
2. `DEPLOY_S3.md`：记录前缀与 ACL 两处修正及判据，标注旧段落已作废。
3. 本篇长文实现与校验脚本（26 条双语路由 / 52 页）随附入库。

### `yipex-growth` @ `3aa67ec`

1. `yipex_factory/web.py`：`YIPEX_S3_PREFIX` 默认值同步为 `website/assets/site`；
   发布时把 `site_qa.routes` 里本篇中英文路径传给 `YIPEX_CHECK_URLS`。
2. App 内发布链路（确认 → 部署 → 线上核验 → `FINAL` 并自动打开）随本文件一并入库。

## 现场事故（必须记录）

- 17:23 第一次按新前缀发布后，**线上整站 403**（S3 `AccessDenied` XML）。
- 原因：该桶的公开读取靠**对象级 ACL**，不是 OAC；上传不带 `--acl` 会把新版本写成私有。
- 处置：对 123 个对象批量 `put-object-acl --acl public-read`，17:26 起全部恢复 200；
  随后把脚本默认改成 `public-read` 并加"上传后统一补权限"兜底，重跑全绿。
- 影响窗口约 3 分钟，期间真实访客会看到 403。

## 线上验证（真实 URL，非模拟）

- 中文：<https://yipex.tech/zh/resources/guides/stablecoin-payin-risk-review-background-audit-materials/>
- 英文：<https://yipex.tech/resources/guides/stablecoin-payin-risk-review-background-audit-materials/>
- `zh/en` 均 HTTP 200；正文 SHA256 与本地构建一致（`d8a3e351…` / `c97ba6eb…`）；
  canonical 正确；已批准 FAQ 原文在线上存在（"所有链上的 USDT / USDC 都能收吗？" / "Can you collect USDT / USDC on any chain?"）。
- `deploy-s3.sh --yes` 8/8 全绿，日志落在任务的 `publish/deploy.log`。
- 任务状态：`WEBSITE_QA → FINAL`，`publish.status=succeeded`，`opened=true`（Mac App 自动打开中文页）。

## 测试证据

```
python3 -m unittest tests.test_publish -v              → Ran 7 tests … OK
python3 -m unittest tests.test_workbuddy_unified tests.test_web → Ran 40 tests … OK
bash -n scripts/deploy-s3.sh                          → 通过
```

## 未完成 / 待确认 / 已知缺陷

- **未验证**：CloudFront 缓存失效没做——本机密钥没有 `cloudfront:*` 权限
  （`ListDistributions` 直接 AccessDenied，拿不到分发 ID）。当前靠页面 `max-age=300` 自然过期，
  所以发布后最长约 5 分钟才全网可见。
- **未验证**：手机端真实设备未打开过本篇；只做了 HTTP/内容核验。
- **待确认**：`website/` 前缀下现在多了一套**完整的旧目标副本**（今天 16:50 那次误传的 123 个对象）。
  按红线不加 `--prune`，没有删；是否清理由负责人定。
- **已知缺陷**：`website/assets/site/` 是"公司共用静态堆"的子目录，语义上不属于官网专用；
  长期应由公司给一个独立前缀或独立桶，本机再用 `YIPEX_S3_PREFIX` 覆盖。
- **已知缺陷**：自检只抽查 8 条路径 + 点名 URL，不做全站 26 条路由遍历（时间成本）。

## 必须让负责人知道的一件事

**增长系统 App 需要重启一次**（他本人双击桌面图标），否则运行中的进程仍是旧代码，
下一次点「发布」还会传到 `website/`、再次出现"成功但打不开"。

## 回滚

```bash
cd ~/Desktop/yipex网页设计/yipex-v7.3
./scripts/deploy-s3.sh --rollback --yes     # 覆盖回 .deploy-snapshots 里最近一份真实线上快照
```

本次发布前快照：`.deploy-snapshots/dist-20261019-172022.tar.gz` 起（120 个对象，`source=remote-s3`，
带每个对象的 VersionId）。回滚**不删任何远程文件**。
