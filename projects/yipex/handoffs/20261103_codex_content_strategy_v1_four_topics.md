# 工作台0.7.1：内容策略V1、四个选题目标与远端更新

2026-11-03。VERIFIED（下列源码、测试、原生包与页面检查）/ 内容效果待验收 / 官网NOT_DEPLOYED。

## 授权与版本

- 负责人提供《YiPex 内容策略V1》，明确要求据此改工作台选题逻辑，“一次最好备选四个”；随后明确“远端的代码一并更新替换，更新版本”。原文备份：[策略V1](20261103_yipex_content_strategy_v1.md)，SHA256 `7638828020e0421914e3c98d55720bc9d05c966ee27a0abd47b44bfd1b4a32a5`，与附件逐字节一致。策略中的示例金额/攻击归因不是获证事实，没有硬编码为生成答案。
- Context revision pinned：`4e3b239152d436ffc915f5b1938871964ded241e`，开工及同步前pull --ff-only成功。
- 源码仓库 `xuejh9-png/yipex-growth`；工作区 `/Users/c0437/Desktop/yipex网页设计/yipex-content-factory`。
- 本轮起点 `b29b989b6dab9f2b4affca06e1ee57e033a6ddb9`，工作树干净，远端任务分支相同，远端main起点 `1306fffafde97dc82ea2e70612523226f1212b35`。核对并保留此前0.7与发布可靠性成果，不reset/清理/强推。
- 实现提交 `2b5ffd5cd364a098136ac44426f27d830795e8ba`、`b4be8e844c465821a633afbff7525a2f94f3e630`、`fcf76828707050adb86d0e3835ecedd45c1df557`；证据 `51f18f7547418f2fa4381bbfc38da2bb0e13d2e7`；版本 `a5e73c6f3201e79bb408d43a4e692a58109514f3`；包验证/截图 `e1c8ca85c97acbe5d8003f7411b9d192a9411148`。
- **已更新远端默认main及本机main：`49fe46835b2467a6490bc85ad638be909c92ed0d`，VERSION=0.7.1**。[PR #19](https://github.com/xuejh9-png/yipex-growth/pull/19)按追加授权从草稿转为正常合并，保留历史；远端base原1306fff在合并前核对未变，expected_head_sha锁定e1c8ca8，merge=true。PR #18的原有提交被包含，GitHub也已标merged；未单独覆写旧分支。
- 已fetch并将本地main快进到同一SHA，工作树干净；`git diff --exit-code e1c8ca85c97acbe5d8003f7411b9d192a9411148 HEAD`无输出/成功，合并后文件与发布前提交一致；GitHub读取main/VERSION确认0.7.1。

## 实际改动

- topic_planner提示词与程序：区分读者原有常识、新增证据及独立判断，新增information_gain门禁。事实准确/标题醒目不等于信息增量；只重复基础机制或无增量不推荐长文，缺可追溯新增证据不能直接生产。保留模型编辑顺序、来源/承诺辅助检查、去重、预算与人工选择，不加新评分系统。
- 自动内部评估默认5→8个方向、半自动4→5，推荐上限5→4；原文读取上限8→12。目标是四个不同的达标选题，不是每题四个标题；每题主标题+最多两个有效备选，不强凑。只做一次规划，不自动多轮付费补足。
- 信息增量与已捕获来源随选题冻结到metadata/简报/Writer，修复只在assessment内引用的资料会从写作输入丢失的问题。行业常识仅作背景，不能重新包装成发现。
- web/API/UI：展示新增认识、短批原因和推荐/达标数量；旧策略缓存提示重生成，最新零通过也不退回旧批次。取消前端硬编码的5/4内部候选数，统一由后端默认控制。
- VERSION/README/CHANGELOG/系统图更新0.7.1，现有签名打包流程用于本机更新；原始策略在Context Hub保存，没有改DECISIONS中的产品/公开事实。
- 新增7项确定性测试与真实候选/截图证据。未安装依赖、增加Agent/后台服务、训练/读取选择偏好；未改CRM/官网/历史批准稿/生产任务库/数据库结构/发布权限或渠道接口。后台静默备份、人工批准和批准后既有生产链保留。

## 实际测试：准确区分SHA

[完整报告及原始输出节选](https://github.com/xuejh9-png/yipex-growth/blob/49fe46835b2467a6490bc85ad638be909c92ed0d/docs/20261103_CONTENT_STRATEGY_V1.md)。在工作台根目录执行：

```sh
/Users/c0437/.local/bin/python3 -m unittest tests.test_content_strategy_v1 tests.test_hot_topic_editorial tests.test_v16_topics tests.test_v07_research_topics tests.test_v2_pipeline -v
# Ran 96 tests in 30.904s / OK
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
# Ran 666 tests in 175.256s / FAILED (errors=1)
```

全量的被测实现SHA `fcf76828707050adb86d0e3835ecedd45c1df557`，666项中665成功；唯一错误仍为 `test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused` / `KeyError: registered`，与本轮起点659项基线是同一失败ID，无新增失败集合。文章11/12的既有真实浏览器QA通过，52/54页，错误0。没有跳过/删除/放宽断言。

版本提交a5e73c6后在该SHA补跑：

```sh
/Users/c0437/.local/bin/python3 -m unittest tests.test_content_strategy_v1 tests.test_hot_topic_editorial tests.test_v07_research_topics tests.test_shutdown -v
# Ran 47 tests in 1.261s / OK
node --check tmp/content-strategy-v1-20261103/ui-final.js
git diff --check
# 均成功
```

fcf到版本提交只增加报告/截图、VERSION及文档，没有修改选题/生产逻辑；其后e1只补包验证报告/截图。未把666项声称成在0.7.1版本提交上全量重跑，合并SHA文件一致性另有git diff证据。CI返回statuses为空，NOT VERIFIED；无独立工程审查，MEDIUM / REVIEW_OPTIONAL。

## 真实生成与工作台

- 实际读取9篇原文/10.9秒，8项文章读取错误，没有把不可读内容或模型记忆补成来源。首次模型API发生IncompleteRead，无completion/usage，费用未知；相同资料快照重试一次成功，没有偷偷重新抓取/替换日期。
- 现有模型配置，API回报deepseek-flash；输入12919、输出24830、缓存12672 token，API142.409秒/调用墙钟142.44秒；按本机费率估算¥0.20237596，非供应商账单，失败请求不能记0。
- 8个评估方向→3个长文候选/1简讯/2研究/2舍弃，**目标4但未凑第4个**。三个候选分别为银行间结算时窗、自建收款的补丁响应、共享技术依赖与支付连续性；详细标题/理由/观点/来源/备选见报告和 [结构化证据](https://github.com/xuejh9-png/yipex-growth/blob/49fe46835b2467a6490bc85ad638be909c92ed0d/docs/editorial-quality-20261103/strategy-v1-evidence.json)。模型判断仍有“先受益于司库而非收单”“暴露窗口由补丁节奏决定”等过强推论待收窄/补证，不能把程序通过称为事实已获证。
- 正式工作台只读取这个真实计划用于展示，没有点击选题/批准，没有创建正式文章或再付费生成正文；选择/简报/证据冻结用隔离回归覆盖。入口：YiPex 工作台.app → 内容 → AI自动推荐选题与标题 → 结合近期热点。
- 实际页面查看3卡、展开备选及降级方向、新增认识/短批提示/推荐统计，1440/1024/768/390宽无横向溢出、pageerror=0，截图已打开复核。本轮真实模型运行于b4，之后仅统计文案/版本/文档变化，未改变生成输入或手工改标题。

## 0.7.1本机App更新

- 队列确认空闲后正常退出App，执行现有 `./build_mac_app.command`，原生Swift编译、固定受信任YiPex Local Code Signing签名、`codesign --verify --strict`均成功，无新依赖或权限调整。
- 已安装 `/Users/c0437/Desktop/yipex网页设计/YiPex 工作台.app`；Info.plist、Python包`__version__`及实际页面均为0.7.1。`capture-071.cjs`实测输出 `{version:0.7.1,cards:3,target:4,errors:[]}`；[0.7.1截图](https://github.com/xuejh9-png/yipex-growth/blob/49fe46835b2467a6490bc85ad638be909c92ed0d/docs/editorial-quality-20261103/workbench-0.7.1.png)。
- 上一包实际0.7.0已逐文件核验压缩备份在 `.factory/backups/mac-app/20261103-142431-v0.7.1.1KggIm/rollback-app.tar.gz`。目录名按新打包版本命名，已读取归档Info.plist确认内容是上一版0.7.0，没有误称备份也是0.7.1。
- 这是源码与本机应用更新，官网生产NOT_DEPLOYED，线上SHA UNKNOWN；未发布新文章/分发。

## 遗留

- **已知缺陷**：既有registered测试错误；模型仍可能高估信息增量或给出过强因果，备选标题自然度仍须实际编辑验收。没有将策略示例的交易授权归因视为已证明。
- **未验证**：更多新批次能否稳定得到4个达标方向、全部外部源可读性、真实手机、CI、独立工程审查、新稿正文至发布全链路；既有流程保留不代表已对这批发布。
- **待负责人确认**：实际选题/标题/后续成稿质量；业务信任、询盘与返工改善未验证。代码main合并与版本更新授权不等于批准具体选题或对外事实。
- 本机CURRENT_TASK已记录完成、版本、SHA、证据及遗留；它不是源码仓库跟踪文件。Context版本入口仅更新已验证的0.7.1源码/本机状态，不改长期业务决策或其它官网任务状态。

## 回滚

如需撤销本轮策略和0.7.1并保留上一轮0.7.0，在核对后续改动后普通反向提交：

```sh
git revert e1c8ca85c97acbe5d8003f7411b9d192a9411148 a5e73c6f3201e79bb408d43a4e692a58109514f3 51f18f7547418f2fa4381bbfc38da2bb0e13d2e7 fcf76828707050adb86d0e3835ecedd45c1df557 b4be8e844c465821a633afbff7525a2f94f3e630 2b5ffd5cd364a098136ac44426f27d830795e8ba
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
```

保留b29b989及其之前0.7/发布可靠性成果，不直接revert整个合并提交而误撤旧成果，不reset/强推。App可在代码回滚并退出后用同一既有打包脚本重建0.7.0，或用上述经核验上一包恢复；先核对实际版本/签名。不得以回滚为名清理真实选题和选择档案；本轮无官网生产部署需回滚。
