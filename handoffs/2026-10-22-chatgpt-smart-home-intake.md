# Handoff — 智慧家｜2026-10-22 ChatGPT 讨论归档

- **任务**：用户授权在私人 GitHub 上单开一个叫「智慧家」的项目，记录今天奔驰导航、盒子、自研与电视 Launcher 的探索，未来再继续。
- **仓库**：`xuejh9-png/my-ai-context` PRIVATE / main。
- **Context revision pinned**：`56884879d938843a66e6551cff3db07f91f7ab16`（本次写入前通过 GitHub 连接器检索到的远端最近 commit）。
- **执行方法**：直接通过 GitHub 连接器读取 `README.md`、`AGENTS.md`、已有项目结构，逐文件在主分支创建全新目录；无本地 git checkout，未运行 git pull、CI 或软件测试。
- **风险/审查**：ROUTINE；REVIEW_OPTIONAL（只新增私有文档）；无独立审查，文档本身不声明代码验证成功。
- **提交记录（本次真实接口返回）**：
  - `projects/smart-home/README.md` → `81e7704657f0d3eedb7c9135b431d8af7333747c`
  - `projects/smart-home/PROJECT_CONTEXT.md` → `970d26e7afff5aacdb91572662919ab17ea8373c`
  - `projects/smart-home/DECISIONS.md` → `f3109ab8b1987e67810abb75dfc977fd871911a4`
  - `projects/smart-home/CURRENT_STATUS.md` → `673884ea7e7cb2e5f08407f5ca5c06aedca7363d`
  - `projects/smart-home/RESEARCH_NOTES.md` → `d742a6fa21e06b9307bdcd8301759a554c5d6d06`

## 当天对话的主要脉络（归纳，不是逐字聊天全文）

1. 起因：父亲开 2022 款**美规**奔驰 GLS 450；使用华为或 vivo 导航需要操作手机，用户希望优化原车中控体验。
2. 最初探讨 CarPlay/Android Auto、协议盒子和安卓计算盒；用户追问计算盒具体职责，以及是否会失去蓝牙音乐、座椅记忆/按摩、空调等奔驰原厂控制。
3. 明确手机端 **HarmonyOS 不能当成 Android Auto 的通用兼容机型**；后续用户确认**接受依赖手机**，但要求华为+vivo、自动无线连接、交互极简。
4. 看到了商业协议转换器方案。用户认为其 GUI 生硬，但如果再购买硬件、自己拼个安卓系统，无非是重复现有产品，价值不足。
5. 用户解释真实动机：受到近期 GitHub 热门的“家用电视桌面去广告/极简接管”改造启发，想探索相同逻辑能否应用于奔驰；并非单纯比价选配件。
6. 讨论结论：将“立即解决父亲导航”和“研究封闭设备的可逆界面改造”视为不同目标。电视通常有 Android ADB 与 Launcher 入口；目前**不能证明 MBUX 有相同权限**，也不应修改车辆安全相关系统。
7. 用户最终指令：自己查找 GitHub 电视项目，在 GitHub **私有项目**建「智慧家」，归档今天的交流；**暂停**，等用户想起再继续。
8. 本次外部核查识别高概率参考项目 `Gathin23/cleanyourtv`，另见 `pengchujin/aerial-tv`。二者具体链接与评估见 `projects/smart-home/RESEARCH_NOTES.md`。
9. **信息纠偏**：厂家官方页面 `X1HI/X2HI` 主要写 HiCar，不宜未经验证声称覆盖 vivo；可在未来测试明确同时注明 HiCar+ICCOA 的产品，但所有实际兼容与音频共存均未知。

## 状态与可验收结果

- **VERIFIED**：私有仓库身份、读取既有仓库规则、发现电视开源项目与官方资料、以上新文档的 GitHub 写入返回 commit。
- **REPORTED_UNVERIFIED**：用户实际车型、手机使用体验与需求；未做实车诊断。
- **NOT VERIFIED**：MBUX 软件可修改性、CarPlay 物理接口、任何转换盒与该车/双手机的实车兼容、座椅与多媒体在投屏时的切换体验。
- **NOT DONE**：没有安装或采购任何硬件、没有写应用、没有改变原车软件、没有操作其它项目代码仓库。

## 未来续谈导航

优先打开 `projects/smart-home/README.md`、`PROJECT_CONTEXT.md`、`DECISIONS.md`、`CURRENT_STATUS.md`、`RESEARCH_NOTES.md`。从“电视的 ADB 开放入口能否找到 MBUX 的安全对应机制”开始，不要默认从买盒子开始，不要未经实车验证承诺座椅/蓝牙/倒车影像无影响。
