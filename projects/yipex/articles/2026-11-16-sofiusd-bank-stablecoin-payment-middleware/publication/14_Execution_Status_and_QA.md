# YiPex｜SoFiUSD × Polygon｜2026-11-16 Execution Status

## 已完成

- 负责人已批准 **中文 V1.1**。批准前 V1.1 源文已逐段读取；独立二审清单 P0/P1/P2 的修订结果在原审稿记录，审批发生在 2026-11-16。
- 英文完整专业本地化，六个主体章节、九个来源、重要金额与风险限定语对应一致；已做静态语言对照（不等于读者 A/B 实验或真实页面 QA）。
- 中文和英文 SEO/GEO 各自编制 Title、H1、Meta、OG、Query/Intent、索引路由、canonical/hreflang、Schema/内链与 CTA 规则。
- 2026-11-16 负责人明确禁止旧素材复用，改选 Pexels #36652829（Rafael Rodrigues，https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/），仓库按编号/作者检索未找到旧使用记录；只完成新来源及授权核查，**尚未下载新原图、做像素去重与裁切 QA**。
- 五环节机制图生成 ZH/EN × desktop/mobile 四个 SVG；中文桌面与英文移动静态实际渲染检查过，SVG 结构可解析。
- 形成公开渲染候选文件（非自动部署品）；按明示 exclusion log 只处理元数据/内部审批句，保留事实与论证。

## 静态 QA

- `python qa_static.py`：**PASS**（六个章节，九个来源引文，全部关键跨语言数量及单位有对应，零禁用词，四个 SVG XML 合法，公开渲染候选无内部编辑指令）。
- 没有生产源代码修改、构建、线上的真实浏览器或移动端 QA：**NOT VERIFIED**。
- 当前外部搜索结果仍可检索到 YiPex 旧文章/主页上出现 D-074 限制的旧币种内容；这可能是抓取缓存，也可能是现网未完全清理。必须由工程实施方核查**最新源、最终构建与现网页面**；本轮不能推断现网已修复或已失败。

## 发布风险/未完成

1. **Product/publication scope**：中文已批准但不等于产品可用性独立验证。保留“USDC 为当前官网公开展示”措辞在批准正文，需与实际公开页面一致；若最终现网不一致，不能不经沟通悄悄更改事实。
2. **Photo pixel QA**：官网现成图片像素和有效裁切、OG 分辨率未实测。
3. **Browser QA**：中英文全套桌面和 360/375/390/414px 窄屏未实测。
4. **Build/Deployment**：未在 `yipex-website` 仓库实施，不宣称 GitHub 源码已更新或网站已上线。
5. **Internal CTA note**：源稿尾句属于内部审批指令；public render 有完整 exclusion log，工程不得把内部备注渲染给客户。

## 可接续的下一动作

工程执行者在已连接的 `yipex-website` 仓库取本交接包的批准文稿、双语 SEO、封面索引及四个 SVG，按 `13_Codex_Implementation_Task.md` 实现；完成真实构建、截图与完整 QA 后按授权决定正式发布。任何未验证状态必须如实保留。
## 新增素材要求（2026-11-16）
原先复用 RDNE #8783533 / 官网 import-export 图片的方案已被负责人撤销。新来源为 https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/；不是实际下载完成或通过二进制排重的图片。工程阶段必须重新下载、去重、裁切和浏览器检查，未通过不许发布。
