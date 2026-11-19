# PORT-003 · 海岸小岛归档交接

Context revision pinned 为 `5cb17ba5e765414ca44d0c1e3a1cd0137a394215`。负责人已选择小岛与三人定妆，退回了首版实机近景效果，要求暂停并上传。对应[任务 #19](https://github.com/xuejh9-png/my-ai-context/issues/19)。

## 已归档的两个版本

| 可取回的版本 | 内容 |
| --- | --- |
| [原版框架 d26d57f](https://github.com/xuejh9-png/portfolio-island/tree/d26d57f3c44d0d135dafe144a91b80adde8fa315) | 新建私有工程仓库的首个提交，完整 SHA 为 `d26d57f3c44d0d135dafe144a91b80adde8fa315`。包括原始单文件 HTML、对应源码及角色生成材料、定妆原图与 PDF、历史探索、原操作测试和六张负责人近景截图。 |
| [未完成修复 bdc642e](https://github.com/xuejh9-png/portfolio-island/tree/bdc642e3e0b09143038dcd2ea53b22cd543e55f9) | 以上述原版为父提交，完整 SHA 为 `bdc642e3e0b09143038dcd2ea53b22cd543e55f9`。含新地面取样、相机草稿、宠物网格与独立截图、岛主原始 CC0 素材和已提取数据。 |

## 本次归档实际核对

- **VERIFIED**　对原版 SHA 用 `git archive` 导出工程，在独立临时目录运行原 `build.mjs`，以项目指定的 Three.js 与 esbuild 版本重建。用 `cmp` 比较重建 HTML 与用户所见原件，退出码为 0。
- **VERIFIED**　通过 GitHub 的 Git Tree 接口将两提交的每个文件路径及对象 ID 与本地逐一核对。原版 84 个文件、修复分支 116 个文件全部匹配，默认分支为 main，工程仓库为私有。
- **VERIFIED**　从 GitHub 重新下载主分支 HTML，文件大小为 3,463,518 字节，SHA-256 为 `07fee5e27345168c691dc0993acba32aaa0f4ad394a3b2192a731508931351a9`，与原件和重建件相同。
- 原版键盘、触屏、边界和环岛结果保存在工程的 `work/island-qa/final/report.json`。归档这一轮仅复核文件和构建，未重跑这些历史交互检查。CI 未验证。此次是常规存档，未进行独立代码审查。

## 暂停位置与复看

已知缺陷是角色近景和侧面形体失真、双宠细节差及穿插、脚底与阶面或坡面接触异常。修复分支的主角尚无完整身体、穿着和步态，宠物仍有眼形及衣裙穿插问题，新角色尚未接入整岛。整岛近景复验和新版移动端性能均未完成。后续技术与美术路线由负责人讨论后决定。部署状态为 NOT_DEPLOYED。

如需取回原版，在工程仓库执行 `git archive d26d57f3c44d0d135dafe144a91b80adde8fa315 -- 'outputs/海岸小岛简历' | tar -x -C <空目录>`，打开导出的 index.html。草稿可按上表第二个 SHA 单独检出。
