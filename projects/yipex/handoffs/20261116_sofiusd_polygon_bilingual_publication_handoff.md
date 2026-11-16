# YiPex｜SoFiUSD × Polygon｜批准稿双语交付及 GitHub 任务交接

**日期**：2026-11-16  
**请求**：负责人先批准中文 V1.1 并要求继续双语、SEO/GEO 与视觉准备；随后明确要求“上 github 然后我去发布任务”，并新增硬约束“不能用已经用过的素材”。  
**同步仓库**：私有 `xuejh9-png/my-ai-context`，`main`；**没有修改 `yipex-website` 或 `yipex-growth` 代码、没有生产部署**。  
**最近远端 HEAD（写此记录前只读观察）**：`04cabbca92c536dff99e3b9e6d0b53f5c6ecce0b`。该 SHA 是上下文仓库版本，不是网站构建或测试 SHA。

## 交付文件
- **文章入口**：[projects/yipex/articles/2026-11-16-sofiusd-bank-stablecoin-payment-middleware/README.md](../articles/2026-11-16-sofiusd-bank-stablecoin-payment-middleware/README.md)
- **工程任务入口**：[projects/yipex/articles/2026-11-16-sofiusd-bank-stablecoin-payment-middleware/publication/13_Codex_Implementation_Task.md](../articles/2026-11-16-sofiusd-bank-stablecoin-payment-middleware/publication/13_Codex_Implementation_Task.md)
- 在同一 `publication/` 下新建 **21 个文件**：批准的中文源正文、英文专业本地化、公开渲染双语候选、双语 SEO/GEO、术语表、素材清单与许可、素材摆放图、视觉规格、静态 QA 摘要、实现任务、执行状态、封面去重要求、4 个原创 ZH/EN × desktop/mobile SVG。
- 同步更新文章目录入口与文章索引状态；未覆写 01–05 历史二审证据。

## 2026-11-16 素材要求（任务不可跳过）
- **禁止已用素材**：原方案复用 RDNE #8783533、官网 `public/assets/website-refresh/industries/import-export/`、`container-port.jpg` 等既有摄影全部撤销；仅重裁切/改名不构成新素材。
- **唯一当前新摄影候选**：Rafael Rodrigues，Pexels #36652829，https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/；Pexels 许可 https://www.pexels.com/license/。
- 已在可检索 GitHub 仓库按照片编号及作者搜过，未发现旧使用记录；**但原图字节未下载、没有完成与本机/线上图片的 SHA/视觉去重或裁切检查**。这是下一环节阻断项。拿不到/发现重复时另选新许可摄影，绝不回退旧图。
- 本篇四种流程 SVG 为新制作的独立素材、非复用图；工程实施仍须移动端和真实浏览器 QA。

## 实际执行与证据
- 本地命令：`python /mnt/data/yipex_sofiusd_publication/qa_static.py`，结果 `PASS / all static checks`。该命令核验六章、九引文、关键数值对照、禁用词零、四个本地 SVG XML、内部备注排除；**不代表 GitHub 版本经过网站构建**。
- GitHub 连接器 `create_file` / `update_file` 已返回各文件写入 commit SHA；回读验证批准 ZH、EN、公开渲染双语候选，以及四个 SVG 和核心封面/工程资料均在远端，内容不为空。具体文件的当前 blob SHA 可由 `fetch_file` 重查。
- 无网站本地工作树或浏览器接入，本次未运行 `yipex-website` 的 build、集成测试、D-074 全站最终产物 Gate、截图和生产部署，全部 `NOT VERIFIED / NOT DEPLOYED`。没有用 GitHub commit 充当发布证据。

## 工程接手方必须做
1. 读取最新 `DECISIONS.md`、`SYNC_PROTOCOL.md` 与本篇 `publication/13_Codex_Implementation_Task.md`；核对 `yipex-website` 最新分支和工作树，避免覆盖同事未提交改动。
2. 下载**新摄影**，按 `15_NEW_COVER_SOURCE_AND_DEDUP.md` 完成唯一性/商标/许可/尺寸/裁切 QA；上传新 Hero/OG 资产，不使用旧图。
3. 以已批准中文源与已本地化英文公开候选为唯一内容输入，集成四个 SVG 和双语 SEO/GEO；不得扩展 YiPex 产品或合规宣传。
4. 完成真实构建、D-074 全站公开产物扫描及中英 × 360/375/390/414px + 桌面 Browser QA；验证 CTA 和来源字段；按适用授权处理预览与生产。
5. 追加真实源码 SHA、测试输入/输出、截图、未解决项、发布证据与回滚办法。无法通过时停在 `BLOCKED_WITH_EVIDENCE`。

## 回滚与状态
本轮仅新增私有编辑资产并更新 2 份 README/索引，均可通过 Git 的**非强推、保留历史的普通 revert**撤销相应提交，不涉及线上回滚。当前最新结论：**CONTENT_HANDOFF_ON_GITHUB / NEW_HERO_NOT_DOWNLOADED / WEBSITE_IMPLEMENTATION_PENDING / NOT_DEPLOYED**。
