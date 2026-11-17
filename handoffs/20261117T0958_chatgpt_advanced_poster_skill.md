# Handoff — 高级海报 Skill v1.0

日期：2026-11-17（用户当地时间约 09:58）  
执行者：ChatGPT · GitHub Connector  
状态：**VERIFIED（仓库文件已提交并可读）/ NOT VERIFIED（在 Codex 中调用本 Skill 的端到端效果）**  
风险：ROUTINE；REVIEW_OPTIONAL；NOT_DEPLOYED（未安装到其他代码仓库或用户全局技能目录）

## Context revision pinned

- 开工时通过 GitHub 远程读取仓库 main HEAD：**83b7ecb56292c5bb8ce8ff97592a5921d19549e3**。
- 已阅读根目录 AGENTS.md、SYNC_PROTOCOL.md；无本地仓库工作树，因此**未执行 git pull --ff-only**，不能据此声称检查过用户本机环境。

## 任务与修改范围

用户批准将刚刚完成的 3:4 诗意复古彩色半调海报方法，固化成名为「高级海报」的 GitHub Skill。

已提交三个新增文件，没有修改业务项目、既有决策、生产文件：
1. .agents/skills/advanced-poster/SKILL.md（生成步骤、边界、八项 QA）
2. .agents/skills/advanced-poster/references/master-prompt.md（动态提示词模板、定向修复）
3. .agents/skills/advanced-poster/agents/openai.yaml（中文显示名称和显式调用样例）

对应源码提交依次为：
- b36bc86081a86e6a2b8c2cecff738fafd1825d8f
- 2489b1d14d1bfd19145dc896d86d4ce887c6f76f
- **9cecd6140139b434fc45927743258d188a62b5e0**（文档内容提交后的 HEAD）

未上传任何用户原图、人物照片或生成海报，Skill 仅包含说明和文本。

## 真实验证证据

验证方法：提交后使用 GitHub Connector 的 fetch_file 在 main 分支重新获取上述三个文件；均读取成功。

- SKILL.md blob SHA：e587007128df01c7e7a163838fcdd17ee20ac9c7；检查 frontmatter、引用、验收段、ORIGINAL 和 3:4 均为 true。
- master-prompt.md blob SHA：f8b99e5dd2ed10a33c8e77234a0fd779490ea7c8；检查 ORIGINAL、CMYK、完整缩略图约束及禁止硬切缝均为 true。
- openai.yaml blob SHA：237fce38de35c6c600dedb346078214f13bed27a；检查中文显示名与 $advanced-poster 调用文本均为 true。

上述为**仓库读回和文本规则检查**，不是 Codex 自动发现测试或真实再次生成图片的验证。未执行本地 CLI、Skill 运行器或视觉模型自动评估。

## 未完成/风险

- NOT VERIFIED：Codex 在具体用户工作目录能否自动发现该 Skill；仓库内部的 Skill 默认仅作用于该仓库及子目录，不代表已安装到其他工程仓库或用户全局技能路径。
- NOT VERIFIED：换照片后的布局稳定性、文案拼写、主体保真、CMYK 圆形网点、原图角标像素级一致性；需要真实样图验收。
- 若图像模型无法保留真实原图角标，应以确定性图片编辑将原始照片缩略图覆盖，不可用模型重绘的小图冒充精确保真。
- 无 API Key、CRM 原始数据或敏感附件。

## 接手与回滚

后续 AI 可在本仓库内阅读并显式调用 $advanced-poster；若要跨其他项目使用，应在用户明确授权后复制/安装 Skill 到目标仓库的 .agents/skills/ 或用户级目录，之后进行真实生成与视觉验收。

若需要撤销此次三项 Skill 新增，核实远端最新状态和改动后，从新到旧执行普通反向提交：git revert 9cecd6140139b434fc45927743258d188a62b5e0 2489b1d14d1bfd19145dc896d86d4ce887c6f76f b36bc86081a86e6a2b8c2cecff738fafd1825d8f 。不强推、不删除历史。本 handoff 可作为审计记录保留。
