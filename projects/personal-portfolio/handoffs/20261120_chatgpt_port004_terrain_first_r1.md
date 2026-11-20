# 2026-11-20｜PORT-004 / Resume v1.5 R1 造景顺序纠偏（ChatGPT → Codex）

## Context revision pinned / 同步状态

- 开始更新共享上下文前通过已连接 GitHub REST 读取到的 my-ai-context/main commit：`38c70c74515630d6e4f8965220219a5d5c443e71`。本执行环境使用已授权 GitHub connector 读写，**没有本地 checkout / git pull --ff-only / git status**；不能声称查看过 Codex 或 Astra 的本机工作树。
- 工程仓库：xuejh9-png/portfolio-island；本次施工任务文档已提交到 `work/resume-v1.5-asset-first-visual-mobility`。通过 GitHub branches 回读确认本轮最新工程分支 HEAD：`b559844ade6e51c5952d91cd823b41d42b0ce5df`。
- 工程 Issue： https://github.com/xuejh9-png/portfolio-island/issues/2 （本轮已更新标题和正文；这不是 Git commit）。
- 项目 Context 权威记录：D-PORT-015 已加入 DECISIONS.md 顶部，CURRENT_STATUS.md / PROJECT_CONTEXT.md 前置最新覆盖说明；不删除旧 D-PORT-014 等历史。

## 用户提出的真实问题与纠偏

1. v1.4 实机图显得地形平板/数学鼓包、岸壁与路线僵硬、植被少且不自然；局部先精修再扩整岛容易导致拼接/尺度/风格失真。用户提供的概念图只是整体山体高差、松树冠幅、暖色岩石、步道和海水质感方向，不要求精确复制布局。
2. 用户强调本轮原 PORT-004 所列 P0 问题全部仍然成立且保持最高优先级；需要变更的是 Agent **执行策略**，不是降低问题优先级。
3. 决策：**Gate A：完整裸山 + 路和石阶占位 + 站点预留 + 海岸轮廓/海蚀拱 + Mage 跑步与通行真实验证，等待审美确认；Gate B：单件素材筛选/微调并风格锁定；Gate C：在同一座山上按地貌整体拼装；Gate D：全岛体验/性能回归与后续魔法 2D 履历。**
4. 取消硬性将 58.10m 主线压到 25–35m 的要求。先让整体山体与路自然，再根据 Mage 快跑真实测量验证效率。继续保留原定版 KayKit Mage、无导览的 WASD、移动端摇杆、海水、01—04/山顶邮筒、未来方案 B。

## 代码与工程证据（先前已存在，非本轮新运行）

- 实际读取本次 GitHub 分支 `asset-first-v3/blender/build_headland.py`，`SECTIONS / shores / hill / surface` 数学生成主体，`promenade` 沿线路做宽路面，`landscape` 随机散布素材，主树候选 6 处。旧 `evidence/assembly-counts.json` 记录实际 island_tree_02 为 2，草本 110、pebbles 43 等；`mage-guide.js` 旧 `walkSpeed=.76` 和 Idle/Walk；`RESUME_V1_4_ACCEPTANCE.md` 记全线路程 58.10m，browser-checks.json 记旧最终邮筒 116.07 秒。
- 此处为**源码审计 + 读取旧运行报告（SOURCE_VERIFIED）**，不是本会话重跑 Blender、Chrome 或手机。此轮**没有实现新地形/下载新素材/渲染/测试**。

## 实际提交文件及核验

工程分支最新 HEAD `b559844ade6e51c5952d91cd823b41d42b0ce5df`（文档提交）；新增两份：
- https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/RESUME_V1_5_TERRAIN_FIRST_R1.md
- https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/RESUME_V1_5_STYLE_LOCK_AND_ASSET_QA.md

更新三份：
- `docs/CODEX_RESUME_V1_5_START.md`：唯一启动入口，指向 Gate A 整岛裸山；
- `docs/RESUME_V1_5_MASTER_EXECUTION.md`、`docs/RESUME_V1_5_ASSET_SOURCING_AND_ASSEMBLY.md`：顶部明确旧局部优先/先资产后地形顺序被 R1 覆盖，保留其历史、素材与许可事实。

**GitHub 工程回读 VERIFIED：** 读取了新启动文档、R1 规范、STYLE_LOCK 文档、主执行规范的 blob SHA/开头和 Issue #2 更新内容，均符合预期。**测试： NOT RUN（仅文档改动，无工程运行）；CI NOT VERIFIED；负责人美术批准 NOT VERIFIED；公网发布 NOT DONE。**

## 下一位 Codex 的唯一动作

在真正拥有本地 Blender/网页运行权限的 Codex 会话中：
1. 打开 Issue #2 与 `docs/CODEX_RESUME_V1_5_START.md`，按 R1 最新优先级读文件；在本地先核对最新远端提交和未提交工作树/必要素材；不能覆盖其他并发工作。
2. **只实施 Gate A**：先完成有自然高差与完整路线、无正式树木/雕塑/装饰岩块的可编辑整岛 Blender 地形，保留 Mage，测试快跑与碰撞、水/海岸对位。
3. 交真实 .blend + Three.js GLB/页面 + 四机位截图 + 实际全程行走视频 + 分段耗时/FPS/碰撞与错误证据；状态 GATE_A_READY_FOR_OWNER_REVIEW。停下来给负责人看造型，不许自动铺素材。
4. Gate A 被否定时返回地形/路网构图重修，而非补撒更多石头或用新滤镜掩盖。

## 回滚与边界

- 文档回滚：在已同步远端且干净的 Git 工作树上，核对提交序列，选择性 `git revert` 本轮文档提交，保留 v1.3/v1.4 历史，禁止 `reset --hard`/强推。Issue 编辑需要单独恢复其旧正文，git revert 不会改变 Issue。
- 本轮没有付费购买、生产发布、密钥写入、业务系统修改或本地电脑操作；按风险为 ROUTINE / REVIEW_OPTIONAL。**GitHub 文档上传 ≠ Codex 已执行。**
