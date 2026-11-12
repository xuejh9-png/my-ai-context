# 静态 Gate 结论与工程验收清单

日期：2026-11-12

| Gate | 当前状态 | 依据/待执行 |
| --- | --- | --- |
| 中文正式正文 | PASS（此前批准） | 01_Approved_Article_ZH.md |
| 英文本地化/内容一致性 | PASS（此前文档审校） | 02、06、07 |
| SEO/GEO 双语元数据方案 | PASS（文档静态 QA） | 08、09、10；并非已部署 |
| 是否需要视觉 | PASS | 一张新闻主体真实照片 + 同源 OG，正文不额外配图 |
| 图片来源和官方许可 | PASS（来源层） | Pexels #19335816、官方 License |
| 原始图片下载/文件完整性 | NOT VERIFIED | 本轮无法获得实际 JPG 二进制；交工程 Agent 下载 |
| Hero/OG 裁切和手机可读 | NOT RUN | 取得源图后生成并目检 |
| 官网文章源代码 | NOT IMPLEMENTED | 下一阶段在 yipex-website 施工 |
| Build / Runtime SEO / Schema | NOT RUN | 工程执行后附真实日志 |
| 中英浏览器视觉 QA | NOT RUN | 1440 / 360 / 375 / 390 / 414px |
| CTA 与 Lead Intake 回归 | NOT RUN | 保持接口不变，实际测试 |
| 生产部署、上线页面、Google 索引 | NOT DEPLOYED / NOT VERIFIED | 单独发布授权与上线观察 |

关键验收：中英各 6 个 H2；保留全部正文段落与 [1]–[5]；中英 H1 原样、SEO Title 独立；标题、Meta、图片与各自路由一致；德银支持 BTC/ETH/USDC/EURC/EURAU 是第三方事实，不扩展 YiPex 仅 USDC 的官网口径；托管不等于银行存款、更不等于完成 FX 或企业法币付款；封面不是合作证明。

应保留失败证据（HTTP、MIME、构建错误、浏览器截图、断链）并定位问题，不能静默换素材、跳过失败测试、用静态文档 PASS 冒充工程 PASS。

交付边界：ChatGPT 本轮完成选图、许可来源核对、视觉路由、素材映射、可执行 Codex 包，未取得图片二进制，未修改 yipex-website，未运行浏览器，也未部署。