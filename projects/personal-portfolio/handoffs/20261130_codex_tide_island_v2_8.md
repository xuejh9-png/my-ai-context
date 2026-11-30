# 2026-11-30 · 潮汐观测岛 v2.8 定版

- **Context revision pinned** `e394fd6108421ff04fa8822f4dd5a6c727829a77`
- **负责人决定** 将英国站创业手记装入青铜鲸像，固定整岛 v2.8。记忆棉枕单品口径来自负责人的经营回顾，展示时段、销售额和结算毛利润取自原始领星截图。[D-PORT-020](../DECISIONS.md)
- **工程提交** 远端 `main` 从 `6c43da4e0720bba83d02aff26efb537d473a7866` 快进到 `9d76f7205b04ccf1ccac53d6b94e5597f9391ddc`。附注标签 `v2.8` 指向同一提交。[正式发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.8)

## 实测记录

- **批准稿** 仓库内 `readers/commerce.html` 与负责人确认的独立网页逐字节一致，SHA-256 为 `4e394e47573005c9422f691159648ba1665ca4a47d62f93e31026aa493f23636`。嵌入时为离线页内跳转设置了基准地址，并为较矮的桌面窗口调整留白，使 Miti 在首屏可见。[独立项目页](https://github.com/xuejh9-png/portfolio-island/blob/v2.8/tide-observatory/work/tide_model/readers/commerce.html)
- **复打包** 从上述提交用 `git archive` 提取打包输入，通过 Python 3.13.12 运行 `pack.py`。复建的离线 HTML 与交付文件逐字节一致，SHA-256 为 `20b66153bedb42543f778338b04904650a0ef8617b802a0eb7890c30d9384147`。
- **岛上交互** 用桌面键盘和 Chrome 模拟触屏从栈桥实走。两端均进入鲸像项目页，放大原图定位账号姓名，展开普通商品详情和 A+ 图文对照，查看经营环节，返回鲸像并重新打开。重开后保留先前展开的章节。桌面五个读点与模拟触屏四个读点均可返回原地，九次角色坐标偏移均为零，浏览器错误为零。
- **定向回归** 从工程提交的干净副本执行 `node tide-observatory/work/tide_render/commerce-reader-check.cjs <发布网页>`，结果为 `PASS: whale, single-product figures, original report, product comparison and return`。可按工程说明复测。[源码与命令](https://github.com/xuejh9-png/portfolio-island/blob/v2.8/tide-observatory/work/tide_model/STAGE.md)
- **Blender** Blender 5.3.0 在禁用自动脚本的后台模式下打开了交付工程，读取到场景及 572 个对象。该工程 SHA-256 为 `19b0861108ec7a4524b9cef61160af92eba8fb6f8f56f9e6e81eed6bdc71b74a`，与 v2.7 的模型基线一致。
- **远端回读** GitHub Latest 返回正式标签 `v2.8`。用 `gh release download v2.8` 重新下载三个附件，网页与 Blender 通过 `shasum -a 256 -c SHA256SUMS`，三个文件和本地定版逐字节一致。

后续开发先核对 GitHub Latest。英国站手记在第三站，v2.7 的标签及附件可用于复查此前的版本。[最新发布](https://github.com/xuejh9-png/portfolio-island/releases/latest) · [v2.7 历史发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.7)
