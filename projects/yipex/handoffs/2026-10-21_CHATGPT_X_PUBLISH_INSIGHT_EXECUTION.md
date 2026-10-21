# YiPex 工作台 · X 发布闭环与轻量内容升级 · 2026-10-21

## 状态：IMPLEMENTED_ON_GITHUB_BRANCH / TEST_NOT_RUN / MAC_UAT_NOT_VERIFIED

- **负责人授权**：2026-10-21 当前聊天明确指令“全部问题都上线 github 然后立即执行”。权限范围仅 GitHub 工单、代码实现、PR 和项目交接；未授权在未知状态下覆盖本机正式记录、付费接口、真实 X 外发或生产 S3 更新。
- **开始时本项目共享 Context main**：`9c05a731fb6c268f184c9063089790329229630b`。
- **本次增长系统 main 基线**：`7b8f1e59e99229a6babce5dee3a0f4ad0479ef14`，2026-10-21 发布登记“链接可选”已存在。
- **代码库**：https://github.com/xuejh9-png/yipex-growth。
- **代码写入方式**：GitHub Connector，直接向独立分支逐文件提交；**没有访问开发 Mac**，不等于本地仓库已 pull、App 已打包或运行时已生效。

## P0 · #9 → PR #11
- Issue：https://github.com/xuejh9-png/yipex-growth/issues/9
- PR：https://github.com/xuejh9-png/yipex-growth/pull/11
- Branch：`fix/x-publish-dashboard-20261021`
- 远端 head：`059a672562f66c868e66a7d3c1a4cc87c20a4c67`
- 在 Mac WKWebView 不依赖原生 JS `confirm()`；“我已发出”点击即明确确认，请求在途禁重复、失败恢复、成功刷新详情。
- 首页待办按文章×渠道去重；同篇三条草稿只计一个渠道待办，一条发布后其它未选候选保留但不再催办；频道概要优先显示已发布数量；最近文章按实际发布活动排序。
- 清理必须回填 X URL 的过时显示；人工确认无 Post ID 时明确证据级别。
- 追加测试文件：`tests/test_distribution.py`，**未执行**。

## P1 · #10 → PR #12（stacked，依赖 PR #11）
- Issue：https://github.com/xuejh9-png/yipex-growth/issues/10
- PR：https://github.com/xuejh9-png/yipex-growth/pull/12
- Branch：`feat/x-insight-reuse-20261021`
- 远端 head：`4354c928d7fc069538c2e54985ee3b863aff202f`
- PR #12 base = PR #11 head branch，后者合并后需复核堆叠 PR，不能错把两套更改重复合并。
- 新增独立英文无链接帖子模式 `content_mode=insight`。模型输入限批准的英文正文与公开 evidence，另有提示词；最多两次确定性 QA 修订，未通过不保存为待发布。
- 稳定 `insight-01` ID，复用已有分发存储与状态机，不覆盖现有 traffic 候选，不制造任何 UTM/网页导流归因，无 X 付费 API。
- 人工发布确认可复用同一 X Web Intent 流程；独立观点无官方文章 URL 前置校验，但仍须有英文批准来源、通过风险 QA，且必须真人在 X 发布后登记。
- 本篇 `codex/assets` 中、且载于 `06_Visual_Asset_Manifest.md` 的图片作为**可选**复用候选；无素材时正常纯文字发布。没有外部图片搜索，也**不能在 X 自动上传图片**；网站资产许可不自动等于社交媒体许可。
- 自建 UI 动作“生成无链接观点”；已有“只生成 X”不变。追加同文件测试，但尚未执行。
- **内容局限**：当前新增的是明确的事实/形式/长度确定性 Gate 和原文约束；它仍不是对每一条 X 观点进行了已实测独立语义审稿的 Production Content System。需要小样本实稿质量评价，不能以 prompt 成功代替事实审核。

## 依赖与冲突
- 旧 PR #4 GEO + X 首评导流基于旧分支、与当前 X 免费发布流程有交叉，**不自动合并**；需单独重审，可不做。
- 内容级 CRM 归因真实丢字段的问题仍在 Issue #7；本轮没有触碰官网生产 API/飞书 schema。无链接 insight 自然没有直接 UTM 点击链路。
- 微信草稿、官网发布权限、客户 PII 等当前批准边界未改变。

## 验收 Gate（WorkBuddy 在实际 Mac 上执行）
1. 安全 pull：保护 `.factory`、`content-jobs`、真实 X 发布记录、.env；核对 repo branch 和正在运行的 App root，勿盲目覆盖/清库。
2. 在 PR #11 检查：`python3 -m unittest tests.test_distribution -v` + `python3 -m unittest discover -s tests -v`，全量失败 ID 与已知基线集合比较（不能只报成功个数）。复核 Python 语法、打包、WKWebView 点击、API 存储与重启后首页一致性。
3. PR #12：先同样跑上面测试；使用隔离样本生成一条无链接 insight，确认无任何 URL/UTM 且 QA 挡住低质/外链；再真实单帖 Web Intent 预填；**真实 X 对外发送由负责人亲自执行**，回工作台登记后检查状态。带链旧 X、公众号逻辑必须不回归。
4. 素材：原本已有 approved manifest 且本地存在的图片才展示；实际 App 内文件保存、图片大小/可读性、外部使用许可须单独核实。没有素材不阻断纯文字。
5. 测试未跑、PR 未合并或 Mac 未实际拉取时，状态必须保持 NOT VERIFIED / NOT DEPLOYED。
6. 最终合并、Mac App 打包/安装、可能的线上部署遵守现有确认机制；禁止强推。合并后用 `git revert` 作为源码撤销，不当作生产回滚。

## 本轮证据
- 两个 GitHub Issues 已创建，两个 PR 处于 `DRAFT`，远端 PR files 回读：PR #11 改 3 个文件，PR #12 相对其 base 改 7 个文件。
- **本次没有执行** Python unit tests、独立浏览器/原生 UI UAT、真实社交平台发布、Mac .app 构建、生产 API 或官网发布。请勿补写虚假 PASS。
