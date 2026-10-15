# YiPex 独立自动化测试条件核查（2026-10-15）

- **执行**：WorkBuddy · **依据**：AI Context Hub Issue #9（Goal A：可复现的自动化测试与证据）
- **本轮硬约束**：未修改线上官网、未触发正式部署、未读写生产 CRM 数据
- **方法**：在**干净环境**实际执行（本地克隆到 `/tmp`，其 HEAD 与 GitHub 远端 SHA **完全一致** ——
  由 `git ls-remote` 单独核验；同一 commit SHA 即同一份内容）

---

## 0. 结论速览

| 仓库 | 现状 HEAD | 能否在干净环境独立跑起来 | 实际结果 |
| --- | --- | --- | --- |
| **增长系统** `yipex-growth` | `a7f429c` | ✅ **能**（纯标准库，无外部依赖） | `Ran 417 tests` → **FAILED (failures=12, errors=4)** |
| **官网** `yipex-website` | `5430bbe` | ❌ **目前不能"开箱即跑"** | 构建因缺目录失败；验收可跑但断言失败 |

---

## 1. 官网：两个可复现性缺陷（实测）

### 1.1 构建在干净克隆里直接失败 —— `review/` 目录不存在

```
Error: ENOENT: no such file or directory, open '.../review/page-manifest.json'
    at scripts/build.mjs:54
```

- **根因**：`build.mjs` 会写 `review/page-manifest.json`（构建清单），但 `review/` 在 `.gitignore` 里
  （第 3 行 `review/`）⇒ **干净克隆里根本没有这个目录**，`fs.writeFile` 因此 ENOENT。
  同样地，`verify-v73.mjs:15` 要**读**这个文件。
- **验证（隔离单一变量）**：手动 `mkdir -p review` 后重试 → **构建成功**：
  ```
  Built 50 complete HTML documents across 25 routes. Output: .../website/dist
  ```
  `dist/` 产出 117 个文件，`review/page-manifest.json` 正常生成。
- **判定**：这是**构建脚本的缺陷**（没自建输出目录），不是内容缺失。
  一行 `await fs.mkdir(path.dirname(file), {recursive:true})` 即可修。**本轮未修**（属代码改动，需批准）。

### 1.2 验收脚本跑通了，但有一条**不可靠断言**

`verify-v73.mjs` 先需要：① 本地服务在跑（`node scripts/serve.mjs`，端口 4171）；
② **Playwright 从绝对路径加载**：`/Users/c0437/.cache/codex-runtimes/codex-primary-runtime/.../node_modules/playwright`。

- 该路径**本机当前存在**（所以本次跑起来了），但它属于 **Codex 运行时缓存**，
  **不可移植**（换机器、或该缓存被清理即失效）。
- 实际执行：服务 200、浏览器成功加载，跑到断言阶段后失败于：
  ```
  AssertionError [ERR_ASSERTION]: Article card cover image resolves   false !== true
      at verify-v73.mjs:297
  ```
- **根因（有证据）**：资源中心列表页的卡片图是**懒加载**：
  ```html
  <img src="../../assets/stablecoin-payments-exchange-fiat-payout/04_hero_simplified_flow.svg"
       width="1600" height="600" alt="…" loading="lazy">
  ```
  而脚本在 `page.goto('/zh/resources/')` 之后**没有任何滚动或视口调整**
  （脚本里唯一的 `scrollIntoViewIfNeeded` 在第 187 行，用于文章页，不在这个页面上），
  紧接着就断言 `image.complete && image.naturalWidth > 0`。
  ⇒ 卡片未进入视口 ⇒ **懒加载未触发** ⇒ 断言必然失败。
- **判定**：这是**验收脚本的可复现性缺陷**（依赖页面折叠位置），**不是产品本身的缺陷**。
  修法：断言前先 `scrollIntoViewIfNeeded()`，或对该断言改判 `src/宽高/alt` 而不判"已加载"。

> ⚠️ 诚实标注：本轮**只**在干净环境跑过一次，未做多次重复以量化 flakiness；
> 上述根因是**机制推断 + 标记证据**（`loading="lazy"` + 无滚动动作），不是对照实验结论。

---

## 2. 增长系统：测试能跑，但**与记录基线不一致**

### 2.1 实际输出（原样照贴）

```
Ran 417 tests in 556.255s

FAILED (failures=12, errors=4)
```

### 2.2 与历史基线的差异

| | 记录基线（2026-10-13 14:33） | 本轮干净环境实测（2026-10-15） |
| --- | --- | --- |
| 用例总数 | `417` | `417` |
| 失败 | `5 failures + 1 error` | **`12 failures + 4 errors`** |

**⚠️ 不能据此判定"新增了 7 个回归"。** 两条理由，都成立：

1. **历史基线从未记录测试 ID** ⇒ 无法做"失败集合"的差集比较。
   这正是 Issue #9 §A.3 要求修的问题（"baseline must be recorded with test IDs"）。
2. **干净克隆缺少被 `.gitignore` 排除的运行时夹具**：`.factory/`、`content-jobs/`、`.env`、
   以及同级的 `yipex-v7.3/`、`shared_resources`。部分测试本就依赖这些路径
   （历史记录里已知的 "测试环境资料路径夹具缺失" 一类）。

### 2.3 本轮失败集合（16 项，带测试 ID）

| 测试文件 | 数量 |
| --- | --- |
| `test_web` | 5（`400 != 200` 系列，settings/assets/codex-hint/resume-retry） |
| `test_v2_pipeline` | 4 |
| `test_v3_site_qa` / `test_v3_cancel` / `test_v2_project` / `test_v16_topics` / `test_v15_gates` / `test_editorial_integrity` / `test_codex_runner` | 各 1 |

### 2.4 未做任何"消红"动作

**没有**跳过测试、**没有**放宽断言、**没有**删除测试、**没有**把失败标成"已知问题"来蒙混。
本次结果按原样上报。

---

## 3. CI 状态（Issue #9 §A.3）

- 两个代码仓库**都没有配置 CI**，GitHub 上**没有任何 Actions 运行记录**。
- ⇒ 按 Issue #9 的规则：当前状态是 **`NOT VERIFIED`（no CI configured）**，**不是 `PASS`**。
- 建议：**先把失败基线（带测试 ID）固化**，再谈加 CI —— 否则 CI 会长期红灯，
  红灯会失去信息量（"已知红基线不构成放过新回归的理由"）。

---

## 4. 建议（**均待用户批准**，本轮未执行）

| # | 建议 | 风险 | 备注 |
| --- | --- | --- | --- |
| 1 | 官网 `build.mjs` 自建输出目录（一行） | 低 | 让官网"开箱可构建" |
| 2 | 官网验收脚本：Playwright 改可移植解析 + 卡片断言前先滚入视口 | 中 | 触碰验收脚本，改后须重跑并留证 |
| 3 | 增长系统：把失败基线**带测试 ID** 固化为正式记录 | 低 | Issue #9 §A.3 的硬要求 |
| 4 | 两个仓库加最小 CI | 中 | **仅在 3 完成后**才有意义 |

> **本轮不修改任何产品代码**：以上 1–4 均需先获批准。
