# 2026-12-03｜D-013 研究体系转型交接

**Context revision pinned**: d751dfd154ee6b78fd1d5428437123b5f42ed0d8（GitHub connector 读取；无本地 git pull 权限，远端 main 按实际 SHA 核查）。用户已批准名称、手册修订、结构改造、旧 App 退役和归档清理。

## VERIFIED — 远端和本轮文件

- 私有上下文仓库：D-013 主提交 9fe5590d577f9fb2d5aaa562ca5ed80905dfb43f；读回手册、决策、README、当前状态与旧上下文归档。手册 Git blob 0b958c09c4668a03834185526fe49f0047ba3249，唯一权威正文为 INVESTMENT_FRAMEWORK.md。
- 旧私有软件仓库：原基线 0f2a82330e8acb1a5112943d2ee0ad066fed4e08；退役提交 a77e1f24ec4044b3d1a80aef18df1145ce6bf715。仅 README、AGENTS、CURRENT_TASK 及旧文档归档变更；未改程序。#5/#6/#7/#8 均关闭 not_planned，历史内容保留。复查开放工单 0 个。
- 两个既有 ChatGPT 定时任务均成功更新 prompt：大霄框架每日股评（19:00 Asia/Tokyo）、中泰化学增持监控（21:00 Asia/Tokyo）。保留原题目、频率、全部既有研究要求及启用状态；新增 D-013 参考和数据边界。未立即触发运行，未验证下一次运行的 GitHub 可达性或送达。
- Word 阅读副本已生成 7 页并逐页渲染审查，正文和表格按顺序共 93 个文本元素与权威 Markdown 完全一致（忽略封面装饰文字与 Markdown 标记）；原 V1.0 未覆盖。Word SHA256 fb8f78dd8a2f54a0847553c8e0339ae421044a1a0b2f70a8f13f1d6548c2e3a6。Word 附件在本次 ChatGPT 交付中，未上传二进制至 GitHub；后续以 Markdown 为准。
- 真实执行证据：容器 Python 校验输出 “Canonical git blob: 0b958c09c4668a03834185526fe49f0047ba3249”“Word contents: 93 elements; exact content match: True”；render_docx.py 输出 7 页 PNG 并逐页目视确认；远端 GitHub ref 更新成功，读取实际文件/提交；非代码任务，未运行旧软件、单测或 CI。
- 审查：ROUTINE 文档/工单与可逆任务提示更新，REVIEW_OPTIONAL；未执行独立 AI 审查，用户可直接核对。

## 未完成/边界

BLOCKED：Mac 本地真实账本、备份、未提交/未推送源码、实际 App 状态尚未盘点。本轮未删除任何文件内容（将原有效文档替换为新入口，原文完整归档），未卸载或删库；GitHub archived 设置未启用，仅逻辑退役。无可靠数据支撑的旧策略和模型不再作为现行规则。后续研究不能假装历史样本及收益已验证。没有完成 GitHub 与定时任务的端到端写入/自动同步验证。新增规则仍是待验证研究方法。

## 下一步

先读项目 README、手册、决策与 CURRENT_STATUS；执行研究任务第1项，寻找低估/恐慌/政策承接仍下跌的历史反例，准备盲测材料。对原App只做有权限的本机只读盘点与保全建议，不重新施工。无须为这次转型创建新软件或新 Agent。

## 回滚

如需撤销本次变更，先检查远端与本地差异，普通 git revert 9fe5590d577f9fb2d5aaa562ca5ed80905dfb43f（连同本交接后续提交按逆序审查）和旧软件仓库 git revert a77e1f24ec4044b3d1a80aef18df1145ce6bf715；工单由负责人批准后重开；任务提示删除本次新增前缀即可恢复原要求。保留 Git 历史，不强推、不操作本地账本。决策失效必须追加新的批准 ID。
