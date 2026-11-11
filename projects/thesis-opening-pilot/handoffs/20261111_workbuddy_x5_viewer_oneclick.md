# 2026-11-11｜X5 客户级数据查看器「一键版」交接

## 请求与范围

- 负责人指令：“很好，这一版非常好，然后上传 GitHub 我们毕业论文的工作区。”
- 上下文仓库 `xuejh9-png/my-ai-context`（Private），目标 `main`；
  `Context revision pinned` = `3982e773f50beca8ad8d9d8f2940beceff7793a6`。
- 动作范围仅限 `projects/thesis-opening-pilot/`：新增查看器构建工具与说明，不触碰研究决策、实验结果、外部代码仓库。

## 交付物（VERIFIED）

新增目录 `projects/thesis-opening-pilot/x5/viewer/`：

| 文件 | 说明 |
| --- | --- |
| `viewer_base.html` | 上游交付的「X5 安全版中文数据查看器」原件（29,401 字节，无任何数据），用于可复现构建 |
| `build_oneclick.py` | 构建脚本：把三份 `.gz` 原样 base64 内嵌，追加自动载入逻辑，产出单文件网页 |
| `README.md` | 用途、数据边界、构建方法、核对数字、验收结论 |

同时更新 `projects/thesis-opening-pilot/README.md` 的「主要入口」，加一条指向 `x5/viewer/README.md`。

## ⚠️ 未入库的东西与原因（重要）

构建产出的 `X5数据查看器_一键版.html`（27.9 MB）**没有入库**。原因是本项目
`PROJECT_CONTEXT.md` 已写明边界：**“不上传客户级原始数据或预测；数据再分发许可尚未核实。”**
该 HTML 内嵌了 200,039 名实验客户 + 400,162 条客户档案的逐条记录，
与这条边界直接冲突。因此选择「工具入库、数据留在本地」，需要可用文件的人在本地执行一次
`python3 build_oneclick.py` 即可重建。是否改为连数据一起入库，属于改动上述边界的决策，
已提请负责人确认，本手尚未执行。

## 做了什么（技术说明）

1. 在缓存目录读到三份数据，第三项用
   `~/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz`（13.1 MB 预实验汇总），
   **不使用** 670 MB 的 `purchases.csv.gz`（浏览器会内存耗尽）。
2. 脚本不改数据：不重算、不改字段名、不重排、不做 join；只做 base64 内嵌与文案改写。
3. 自动载入复用查看器自身函数 `loadLabels` / `loadClients` / `loadPurchases`，
   按 ①→②→③ 顺序 `await`，成功后隐藏三个文件选择框，避免"还要选文件"的误解。
4. 每处文案锚点校验"命中且仅命中 1 次"，上游改版导致失配时脚本直接中止，不静默产出错版。

## 证据（实测，非推断）

### 1. 数据一致性（Python 全量扫描，与查看器硬校验值比对）

```
实验标签行数: 200039   去重: 200039
客户档案行数: 400162   (期望 400162)
历史汇总: 客户 400162 | 商品行 45786568 | 交易 8045229 | 匹配 200039
期望值  : 客户 400162 | 商品行 45786568 | 交易 8045229 | 匹配 200039
结论: 全部通过
```

查看器对第三项有硬断言（不吻合直接抛错），上述四项全中，故载入不会再弹"数量与项目记录不符"。

### 2. 构建可复现（逐字节比对）

```
$ cd projects/thesis-opening-pilot/x5/viewer
$ python3 build_oneclick.py --out /tmp/rebuilt.html
内嵌 uplift_train.csv.gz       1182423 字节
内嵌 clients.csv.gz            7637755 字节
内嵌 history-main/...csv.gz   13107548 字节
已生成：/tmp/rebuilt.html（27.9 MB）

$ cmp /tmp/rebuilt.html ~/Desktop/X5数据查看/X5数据查看器_一键版.html
（无输出，退出码 0）
```

即：仓库里的脚本重建出的文件，与交付给负责人的那份**逐字节相同**。

### 3. 浏览器端验收（headless Chromium，`file://` 直开）

```
label     : 已加载 200,039 名客户
clients   : 已读取 400,162 条客户档案，与当前实验客户匹配 200,039 人
purchases : 成功：汇总 400,162 名客户，关联 200,039 名实验客户；对应 8,045,229 笔历史交易。
detail    : 三份数据已全部载入：200,039 名实验客户；历史汇总覆盖 45,786,568 行商品记录、8,045,229 笔独立交易。
pager     : 第 1 / 2001 页
排序首行  : ec251b8dbc | 是 | 是 | 45 | 未知 | 105 | 504,490.38 | 2018-11-22 | 2019-03-18
导出      : X5实验客户_1人_中文.csv，381 字节，带 BOM 中文表头
errors    : []（pageerror 与 console.error 均为空）
```

### 4. 边界与限制

- 本仓库**未配置 CI**，以上为单机实测，标 **VERIFIED（本机实测）**，不是 CI 结果。
- 验收脚本是一次性本地 node 脚本（依赖本机 playwright 安装路径），未入库。
- 未重新运行 X5 预实验模型、单测或原始数据端到端流程；研究结论与既有证据不受本次改动影响，也未新增证据。
- 未修改 YiPex、Investment OS 或任何业务代码仓库；未上传任何客户级逐条数据。

## 遗留与待确认

1. **已决定（2026-11-11，负责人）**：不把含客户级数据的 27.9 MB 一键版 HTML 入库，
   “不用，工具就够了”。`PROJECT_CONTEXT.md` 的数据边界**维持不变**；任何人需要可用文件，
   在本地执行一次 `python3 build_oneclick.py` 重建。若日后改边界，须先取得负责人批准并同步修改
   该条说明，不得由 AI 自行放宽。
2. 本机存在同一仓库的两个克隆：`~/Desktop/my-ai-context`（本次操作所在，最新）与
   `~/Documents/ChatGPT/毕业论文`（partial clone + sparse-checkout 仅含 `projects/thesis-opening-pilot`，
   停在 `39ff70f`，落后于 `main`）。后者若继续被使用，需先 `git pull --ff-only`，否则会基于旧状态施工。
3. 上游若再发布新版查看器，`build_oneclick.py` 的文案锚点可能失配；脚本会显式报错中止，届时更新锚点即可。

## 回滚

本次只新增文件与一处文档链接，回滚用普通 revert，不改写历史：

```
git revert <本次提交 SHA>
```

回到 `3982e773f50beca8ad8d9d8f2940beceff7793a6` 即本次改动前的状态。
本地产出的 27.9 MB HTML 与 `~/Desktop/X5数据查看/` 目录不在仓库内，回滚不影响它们。
