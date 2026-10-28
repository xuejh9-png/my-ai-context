# v1.2 暂停交接给 Opus 5.5（负责人明确要求）

Context revision pinned：94ad6dc2d438da0dafde1e1c38c01bedbc2cd053。
工程基线 ce525e9be2b82a9307862a8ecdb0d8662e6cb70b；保留main不变，新增私有WIP分支 `opus-v12-handoff`，本机同一目录仍为该分支。

**Opus先读：** https://github.com/xuejh9-png/agent-workshop-cn/blob/opus-v12-handoff/HANDOFF_TO_OPUS_V12.md

- WIP源码 c3c3905f1da076de052890b7d46cc7020a6c0416；含交接文件HEAD 568c7bf9bfe52e66697da293651866eb907bd4cb，已普通推送。
- G0旧保存按钮实测写SQLite成功，未复现具体故障；原用户Sol/high配置已恢复。原21测试基线和暂停前均21/21，语法检查通过；这些不能代替新功能验收。
- G1/G2/G3仅代码起稿：v12.py设置/项目/对话、经理和员工授权、新UI、增量轮询和完成后分段显示。新功能无真实E2E/浏览器验收，G4/G5未开始；NOT_DEPLOYED。
- 旧8条run字节hash不变，已追加8conversation/16message/8run_link/1project；本机私有备份 `.studio/backups/pre-v12-20261028T174800.sqlite`。私有DB、文件、凭据未上传。
- 独审未完成，静态确认3项待修：P1 loadConversation迟到响应可能跨项目混消息；P2 /api/run缺归属检查；P2 多步失败/取消前序员工回复未持久化。独审只独立跑旧21测试/语法，不能标通过。
- 临时8892进程61716已发送停止；8891仍可能是旧M2内存进程，而磁盘已是新WIP。Opus须核对监听/活跃任务后统一重启，详见接手文档；不要凭当前网页判断新版已完成。
- 负责人因额度选择换执行者，Codex已停止新增施工，待Opus接续，不新建Issue。

未完成、模型/账号验证、迁移和权限测试、UI异步竞态、回滚及具体命令均在工程接手文档；保持原Issue #10。代码未合并main，不强推；数据回滚先停服并备份当前DB，再审查恢复私有备份，不在线覆盖/删除。
