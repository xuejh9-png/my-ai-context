# YiPex 官网现有资产提取与 VI V1.0 整理交接（2026-11-03）

## 1. 任务与负责人授权

负责人明确要求：只以 **https://yipex.tech/**（及 /zh/）和私有 **xuejh9-png/yipex-website** 的真实现存资产为依据；整理、重组，不重新设计；并删除 GitHub 中此前那份「0.4 还是 0.3 的视觉设计」。经核对，旧方案是 my-ai-context/projects/yipex/brand/YIPEX_VI_DIRECTION_V0.3_20261103.md；未发现单独的正式 v0.4 VI 方案文件。

本轮实际动作严格限制为私有 **my-ai-context** 仓库的文档/索引/旧方案删除；不修改官网源文件、不创建新视觉图片、不部署，不调用业务侧系统。

## 2. 来源固定

- Context Hub 开工 main：**79c7f8c4b8b1741d17c33253430d3c5a6cbf58c9**。
- 官网仓库 main：**d9876867befee5ebe91fe75eca2c8960749fb023**；收工复查仍然一致。
- 线上入口：https://yipex.tech/ 及 https://yipex.tech/zh/。
- 读取源码：src/styles/site.css、src/styles/home-v65.css、src/styles/capability-explorer.css、src/styles/v73.css；src/components/home-v73.mjs、money-flow-v73.mjs、solution-sections.mjs、industry-carousel.mjs、about-closing.mjs；logo.svg、logo-white.svg、favicon.svg；src/content/industries.mjs；ASSET_SOURCES.md；scripts/public-image-audit.json。

## 3. 已写入的权威交付文件

- [入口：brand/README.md](../brand/README.md)
- [品牌视觉规范 V1.0（官网提取版）](../brand/YIPEX_BRAND_GUIDELINES_V1.0.md)
- [视觉资产索引 V1.0](../brand/YIPEX_VISUAL_ASSET_INDEX_V1.0.md)
- [AI 视觉复用规则 V1.0](../brand/YIPEX_AI_VISUAL_REUSE_V1.0.md)
- [机器可读资产目录 V1.0](../brand/YIPEX_WEBSITE_ASSETS_V1.0.json)

机器目录从官网 2026-10-23 审计记录的 **46** 个带指纹文件、**21** 个版本化文件路径和 **3** 个已直接核对的 Logo/favicon SVG 合并去重，得到 **61** 条资产路径；各路径直接指向官网原件，**没有复制二进制素材，也没有重新计算 2026-10-23 的图片 SHA256**。

## 4. 旧方案清理与决策记录

- 已删除：**projects/yipex/brand/YIPEX_VI_DIRECTION_V0.3_20261103.md**，提交 **b2b4e3cbc5f42f34bd341a82934bd57aa3c6177f**。仅从 GitHub main 移除，Git 历史仍可查。
- [DECISIONS.md](../DECISIONS.md) 中 D-075 标记 **HISTORICAL / SUPERSEDED**，并新增 D-076 记录最新批准方向：提取现有官网资产，而非重新设计。
- 历史 handoff **20261103_chatgpt_yipex_vi_v03_direction_frozen.md** 保留审核证据，但在文件顶部添加过期提示和新版入口；不能把旧“继续做 v0.4”当成当前任务。
- 不清理旧 Git 历史、不强推、不删除官网真实素材与业务实现。

## 5. 真实 QA 证据与范围

通过连接器执行并回读：

1. **6 份文件存在且可读取**（4 个 VI 入口/文档 + 1 JSON + DECISIONS），README 内全部 4 个相对资源链接都有目标文件。
2. JSON 解析成功，**61 路径 / 61 唯一键**；46 条有 2026-10-23 的来源审计 SHA256。
3. D-076 存在，D-075 已标记 superseded；旧 v0.3 方向文件取回得到 **404 / NOT_FOUND**。
4. 官网仓库 main **仍是 d9876867befee5ebe91fe75eca2c8960749fb023**；没有修改官网代码。

**未运行/未通过但未声称已完成**：浏览器逐像素截图视觉 QA、Logo 跨媒介对比度/印刷、全部二进制素材逐字节验证、外部照片每条当前 License 复核、社媒应用实物样张/品牌识别度测试、网站构建与测试。状态应为 **DOCUMENTED / CODE-SOURCED**，而不是跨媒介 Production VI APPROVED。官网**NOT_DEPLOYED_BY_THIS_TASK**。

## 6. 风险与后续

- **审计历史性**：图片 SHA256 来自官网此前文件，不能等同于最新在线部署 hash；未来用前刷新源仓库。
- **视觉与事实隔离**：部分旧目录文件名带 usdt/usdc 等历史词，不能据此推断现行官网可公开的币种或拿旧图直接发社媒。新公开素材必须复核当期事实、隐私及版权。
- **跨渠道仍未验收**：实际要在 X、LinkedIn、公众号、销售材料使用时，应选择一项真实业务内容做源资产复用样张，然后按手册独立 QA；没有必要再次制作三套新品牌设计。

## 7. 版本与回滚

本轮 GitHub 文档与决策变更通过普通提交持久化；对应提交可在 my-ai-context 主分支历史追踪。需要撤回时应按 GitHub 正常 PR/反向提交更新相应文档与删除记录，不得 force push 抹去已发布历史。恢复旧方案原文可从 Git 历史 commit **a5ccb24e3ff84f456f836492745df76c82d0f25c** 读取；但旧方案已经被 D-076 正式替代，不能自行重新设为权威。

**最终状态：文档写入已验证、旧设计删除已验证；无需工程接手执行，没有线上部署或新素材生产。**