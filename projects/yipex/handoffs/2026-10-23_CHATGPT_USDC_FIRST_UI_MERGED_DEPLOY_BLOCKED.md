# YiPex 官网 USDC 优先展示 — 2026-10-23 工程交接

**结论：源码已完成并合入 GitHub main；未生产发布（NOT_DEPLOYED）。**
**角色：** ChatGPT 本轮直接作为工程实现者完成代码、审查及 GitHub 提交/合并。只有 AWS/Mac 发布运行环境权限缺失才需要对应运维/发布权限的接入，不需要第二位工程师重写代码。

- 授权：负责人在当前对话明确要求官网界面优先展示 USDC，并要求推上线。
- 业务限定：USDC 优先显示属于品牌/示例选择，不是声称 USDC 等于监管许可或合规保证；**USDT 仍是已确认产品支持能力**，不能误删除真实业务/接口/文章事实。
- 源码仓库：`xuejh9-png/yipex-website`
- 源码起点（本轮观察）：`e556c2f154ccd2789a50db059b9b3c5bca0dd38e`
- 源码最终 main（实际回读）：`189af7b107b3631a159fb82921fe0926533c81cd`
- [PR #8（已 squash merge）](https://github.com/xuejh9-png/yipex-website/pull/8)
- 本轮开工上下文基线：`my-ai-context@d4700d8c3b4025152399421397a82063642aec9a`（用户前一轮 SEO 交接后）。

## 本轮直接完成的修改
7 个文件、24 处受控替换：
1. `src/components/money-flow-v73.mjs`：资金流桌面/手机来源 `USDC / USDT`。
2. `src/components/home-v73.mjs`：首页解决方案示意轨道改 USDC；全球网络示意上方 USDC、下方 USDT（含历史未调用分支同步）。
3. `src/components/capability-explorer.mjs`：交互中的 USDC 排第一、默认选中；`$ / ₮` 标识与币种绑定，不因顺序改变变错。
4. `src/components/ui.mjs`：产品卡、小型账户/兑换示意、资源装饰卡优先 USDC。
5. `src/components/product-preview.mjs`：产品截图外围的标签顺序调整。
6. `src/content/products.mjs`：双语产品介绍、FAQ 继续保留 USDC / USDT 均支持，只优先 USDC 的顺序。
7. `src/pages.mjs`：中文首页 Meta Description 双币种顺序调整。

**未修改**：真实产品脱敏截图中的内容、已批准长文/案例、产品实际支持列表、网络/报价/支付功能、留资/CRM、合规声明、发布脚本、SEO 架构。

## 实际核验及状态
- **VERIFIED：** GitHub 实际读取分支和 main，7 文件的每一处 diff 都与预定义文本替换白名单逐字匹配（其余内容无更改）。
- **VERIFIED（有限范围）：** 7 个更改后的 JS 模块通过 V8 JavaScript 语法解析（剥离 ESM import/export 仅用于解析测试）；`moneyFlowV73`、`capabilityExplorer` 在中英文上下文下各自动态生成 HTML，测试手机/桌面来源币种顺序、USDC 位于 USDT 前、USDC 符号与样式匹配，全部 PASS。
- **NOT RUN：** 完整 `node scripts/build.mjs`、`TEST_URL=... node scripts/verify-v73.mjs`、真实浏览器双语/390px/1440px 浏览检查。原因：当前会话无法下载私有全量代码仓库到可运行的公司部署环境；不能把原生 V8 测试替代工程/浏览器验收。
- **NOT_DEPLOYED：** 本轮没有 AWS CLI、AWS 生产凭据、可访问的 Mac 发布工作树或具授权的 S3/CDN 发布插件；`deploy-s3.sh` 未运行、S3 未上传、CDN 未失效，线上 SHA 为 UNKNOWN。任何网页搜索缓存不能替代正式上线证明。
- **CI:** 当前仓库没有可用于本轮的 CI 结果；状态 NOT VERIFIED (CI)。

## 下一步：仅部署环境/权限阻塞
由具有官网现有 **Mac/AWS/S3 部署权限的运维入口** 在**最新已合并 main `189af7b1...`** 上完成：

1. 原有工作区做 `git status`、`git diff`、远端 `main` / 未合并 PR 检查，确保没有内容工作台独立发布产生的未同步文章或其他 Agent 未提交变更，禁止 reset/覆盖。对齐 `my-ai-context/SYNC_PROTOCOL.md`。
2. 本地按现有 `scripts/build.mjs`、`verify-v73.mjs` 完整运行，至少人工/自动核对首页中英文桌面 1440px + 移动 390px、产品页中英文、币种交互首选/切换状态，页面控制台无新增错误。
3. 遵守 `DEPLOY_S3.md` 和 `docs/20261022_HANDOFF.md` 的最新发布路径与 S3 快照/回滚流程。特别注意 2026-10-22 已知批量删除保护曾阻断 build/deploy，不允许以绕开安全措施代替修复。若未具备可靠回滚，阻断发布而不是冒险上线。
4. 因负责人已批准本轮上线，**不再重复询问是否同意修改 USDC**；但 S3/CDN/IAM 操作必须在实际拥有权限并通过生产安全门的运行环境中执行。
5. 发布后线上回读中英首页、产品页和浏览器渲染，确认示例 UI 为 USDC 优先、业务仍支持 USDT、已下线的空栏目不会恢复、站点地图和内链没有回归；记录对象数/UTC/线上源码 SHA（如可证明）/快照/回滚/真实测试结果。

## 回滚
- 源码尚未生产发布，暂不需要生产回滚。
- 如果需要撤回 GitHub 合入代码，使用 `git revert 189af7b107b3631a159fb82921fe0926533c81cd`（在新工作树/分支测试后提交，绝不强推）。若此 squash commit 后续被其他变更依赖，先做冲突审查。
- 生产一旦部署，应按当前发布脚本的真实快照机制还原，**不可用 Git 回滚冒充 S3 回滚**。

## 权责
此任务的实现工作已由 ChatGPT 完成。权限缺口只针对正式生产部署；不得擅自扩展 App、合规声称或真实产品逻辑。状态：`SOURCE_MERGED / STATIC_QA_PASSED / BUILD_QA_PENDING / PROD_NOT_DEPLOYED`。
