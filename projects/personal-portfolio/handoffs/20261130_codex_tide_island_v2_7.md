# 2026-11-30 · 潮汐观测岛 v2.7 定版

- **Context revision pinned** `ea024b20f5a845ab4c257d93c6906df05c390f74`
- **工程提交** `portfolio-island/main` 从 `ee55524de34b6c87ace88b43c164d851064522e6` 快进到 `6c43da4e0720bba83d02aff26efb537d473a7866`。远端 `v2.7` 附注标签指向同一提交。[源码](https://github.com/xuejh9-png/portfolio-island/tree/v2.7)
- **负责人确认** 将两站互动整合版固定为 v2.7。GitHub Latest 已回读到该标签。发布同时封存网页、v2.5 精修版的 Blender 场景和 SHA-256 清单。[正式发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.7)

## 实测记录

- **复打包** 从 `6c43da4e0720bba83d02aff26efb537d473a7866` 以 `git archive HEAD` 提取网页输入，运行 esbuild 0.25.10 `viewer.js --bundle --minify` 和 Python 3.13.12 `pack.py`。重新生成的 JS 包和 HTML 逐字节匹配。相较于此前验收的整合 HTML，只更新了浏览器标签页标题。
- **离线体验** 在小岛任务工作区运行下方命令，通过九项地标读点检查，浏览器错误为零。桌面和模拟触屏均完成广东物理案例的录分、位次换算、六校推荐和返回原地，重开读点仍能查看对话。

  ```sh
  ISLAND_REVIEW_OUTPUT=work/island-walk-v2.7 \
  NODE_PATH=/Users/c0437/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules \
  node work/island-walk-review.cjs outputs/v2.7/portfolio-island-v2.7.html
  ```

- **Blender** 以 Blender 5.3.0 的 `--background --factory-startup --disable-autoexec` 读取发布工程，成功加载场景和 572 个对象。
- **发布回读** 用 `gh release download v2.7 --repo xuejh9-png/portfolio-island` 复取三个附件。HTML 和 Blender 通过 `shasum -a 256 -c SHA256SUMS`，三个附件均与封存文件逐字节一致。网页 SHA-256 为 `d2f9cb6f6268b5c1b0ac9ed61ccd6535e654b5fdb400d55b46d12c7a3acfe0da`。

## 接手与历史版本

从 GitHub Latest 核对实际标签后继续。v2.7 的两个项目页在 `tide-observatory/work/tide_model/readers/`，地标绑定在 `stations.json`。实体手机验证和在线部署没有纳入本次定版验收。[复打包说明](https://github.com/xuejh9-png/portfolio-island/blob/v2.7/tide-observatory/work/tide_model/STAGE.md)

需要查看此前的版本时，从 `v2.5-refined` 读取源码或下载附件。今后正式回滚可撤销 v2.7 的源码提交，再同步发布指向和接手索引。[历史发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.5-refined)
