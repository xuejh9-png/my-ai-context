# 2026-11-16｜海外线上主动获客战略按 Stripe 方法定向修订

- **任务类型**：已批准的 GitHub 文档修订（没有修改官网、飞书、CRM、增长系统或外发内容）。
- **用户要求**：把上轮总结的 Stripe 式“证明对客户做过研究”的个性化冷邮件原则、首轮 5 家、机器人审核后分发等要求更新到已有增长战略。
- **修改文件**：[YIPEX_ONLINE_OUTBOUND_COLD_START_PLAYBOOK_20261116_V1.0.md](../YIPEX_ONLINE_OUTBOUND_COLD_START_PLAYBOOK_20261116_V1.0.md)，在原链接原文件内修订，保持历史链接不失效。
- **上下文**：本轮从 GitHub 读到原战略 blob `62f12766603b184e6875f2a20ed4a0d05e81ef00`；阅读过私有项目 DECISIONS、CURRENT_STATUS。通过 GitHub 工具直接操作，不宣称已通过本机 git pull 或已同步本机。
- **GitHub 提交**：内容修订 `79ae72afaa3a2caa1fa39c7688b86f26d6eab47b`；细化规则与标题版本修订 `2cf1e6eee9604f7447d4deffcb7c24ff0dfd192c`。没有代码提交，NOT_DEPLOYED。
- **源引用验证**：[Stripe Atlas - Your first 10 customers](https://stripe.com/en-jp/guides/atlas/starting-sales#prove-you-put-in-some-work) 当日网页检索确认作者建议一段约 3–4 句，研究对方具体信息、指出具体问题、提供价值、提出一个小请求。不是该方法在 YiPex 获客的实验结果。
- **重要执行变更**：17 家候选企业中 5 家 REVIEW（NDL Cargo、EMP Cargo Services、Cheery Group、Simon Import Solutions、NEWACO Grupo），余下 12 家 HOLD；每家公司不同的业务事实/支付摩擦提问；邮件/LinkedIn/WhatsApp 使用边界；机器人只处理已逐行 APPROVED 的邮件，留消息 ID 和失败记录；英文官网链接需先核实，不强制附首封；本人处理实际回复，保留有效 Lead 与候选区别。
- **工作表输入**：会话交付 `YiPex_Stripe式个性化冷邮件_17家机器人发送清单_20261116.xlsx`；本轮**未更改或上传 Excel**，真实企业联系数据不得进入 GitHub 仓库。
- **核验**：Github 文件二次回读（更新标题、5 家企业、审批门槛、Stripe 原文锚点）；静态内容检查均为 true。没有执行发信、邮箱送达、英文官网真实浏览器端到端验证、外部客户回复追踪或 CRM 写入。
- **下阶段**：逐行检查前 5 家企业证据、邮箱、合适的商业外联规则、署名、英文落地页，然后负责人单独批准发信名单；机器人执行并回写。未授权发送保持 WAITING_FOR_APPROVAL。
- **回滚**：若本修订有问题，使用标准 `git revert` 撤回上述修订提交，不强推/覆盖历史；若文件又产生其他修改，先比较差异再选择性撤销。
