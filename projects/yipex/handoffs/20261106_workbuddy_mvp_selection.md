# Issue #24 · v0.7.2 MVP 选题改造（WorkBuddy 施工）

- 负责人：产品负责人
- 执行：WorkBuddy（本机）
- 仓库：`yipex-growth`，分支 `feat/editorial-v072`
- 提交：`6dd04d8f858936a5543ec115dc6a1d65ee116872`（主体）+ `1713243`（推荐卡"标题要你定"提示），已推远端，基于 `de1c10a`
- 状态：**READY_FOR_REVIEW (ENGINEERING)** / 编辑质量未验收

## 做了什么

1. **主视图只分推荐 / 不推荐**：新增 `recommended` 与 `publish_readiness`（ready / brief / research / blocked），
   `top` 改为"值得做的方向"，`rejected` 只剩真正不推荐；旧 `editorial_status` 保留作审计。
2. **推荐按故事价值，不按字数**：`writability=brief` 不再被拦成"只够简讯不进入生产"；
   简讯与待补研究都可以推荐、可以建单。
3. **待补研究仍可推荐，但不许无据发布**：缺口写入 `metadata.unverified_claims`，
   Planner 必须把它落成 `forbidden_claims`；发布前 gates、审批闸门、批准正文一律未动。
4. **每方向 3 个实质不同标题**：审稿题 + 第一轮原题 + 1 个备选切口，各自单独过数字、
   内部话术、承诺词与历史重复检查；审稿新增可选 `alternative_titles`。
5. **人工选择与手改**：三选项 + 「最终标题」输入框；手改标题同样过数字可定位、
   USDT 口径、内部话术、承诺词四道检查；选择来源记进 `title_choice`。
6. **落选给理由**：重复 / 无稳定币产业关系 / 只剩常识 / 通行机制 / 趋势事件不足 / 审稿未核实。

## 证据

- 测试（同一用例两边单跑，基线 `git archive HEAD` 副本）：
  - 选题核心六文件：基线 99 全过，本轮 99 全过
  - `test_v16_topics`：基线 39 项 1 个既有 ERROR，本轮 39 全过
  - `test_content_strategy_v1` 7、`test_stablecoin_events` 39：两边全过
  - `test_web` / `test_workbench_v060` / `test_editorial_integrity` / `test_ui_settings_save`：57 全过
  - 新增 `test_v072_mvp_selection`：13 全过
  - `test_v2_pipeline`：本机与基线副本都会在结束后进程不退出（137），两边一致，未纳入结论
- 真实调用 1 轮（固定 16 篇来源、隔离 runtime）：生成 + 审稿各 1 次，¥0.3803，144 秒，
  `review_status=COMPLETE`。录制证据在本机 `tmp/issue24-20261106/hotspot-v130/`。
- 同源 A/B（同一份模型输出重放，不产生新调用）：推荐 2 → 3；差别只有币安
  （旧：不推荐；新：推荐但 `research`，标题数字需人工改）。三星/汇丰、Circle 两边都推荐。
- 界面：无头 Chromium 渲染真实产物，推荐卡与「不推荐」折叠、3 标题及来源标签、
  「尚需核实」提示、三档准备度徽标均正常，无 JS 报错。

## 遗留

- **未验证**：Mac 原生 App 未重打包/重载；Safari/Firefox 未测；CI 未跑；独立工程审查未做。
- **待确认**：编辑质量由负责人判断；本轮不宣布推荐内容可用。
- **已知限制**：3 个标题取决于模型实给，实测有方向只给到 2 个，程序不凑数、不额外调用；
  `publish_readiness=ready` 不等于发布批准。
- **已知限制**：`test_v2_pipeline` 未能给出回归结论（两边同样挂住）。
- 本轮未合并 main、未发布官网、未写正式文章、正式 `factory.db` 未写入。

## 回滚

```bash
cd yipex-content-factory && git revert 6dd04d8
```

数据：删除 `tmp/issue24-20261106/` 即回到本轮前（正式库未动）。
