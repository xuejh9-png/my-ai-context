# 潮汐观测岛 v3.0.3 · 小跑与移动显示

2026-12-02。[在线访问](https://xuejh-tide-island.kevin-haooo.chatgpt.site) · [v3.0.3 正式发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v3.0.3)

- **工程** 源码提交 `55745a1f40c8b3d2e1a6306b1d5e13cf8566f08d`。[构建与走路验证](https://github.com/xuejh9-png/portfolio-island/blob/v3.0.3/tide-observatory/work/tide_model/STAGE.md)
- **Context revision pinned** `c12559bb6abf274338cda44c1012cd6896d82048`。
- **行为** 普通移动恢复 `Running_A`（2.30），按 Shift 加速（3.12）。石阶上的腿部支撑更平滑。跟随镜头沿障碍物侧面避让，每帧刷新人物骨骼，跑动时局部更新人物阴影。自动清晰度调整在人物与镜头均停稳后执行。
- **发布回读 · VERIFIED** 已核对远端正式标签、GitHub Latest 和三个附件。离线网页重建逐字节一致，下载后 SHA-256 为 `b75e0380ff95a6f5cb5819111cc44c68dc761f2e3d93626a66ea92149e599c59`。[校验清单](https://github.com/xuejh9-png/portfolio-island/blob/v3.0.3/tide-observatory/releases/v3.0.3/SHA256SUMS)
- **浏览器测试** 工程负责人完成了离线 13 段键盘行走与模拟手机摇杆回归，普通移动均进入 jog。石阶实录记录了 210 个原速采样帧，并单独测试慢帧。线上发布状态为 succeeded，部署源为 29905760a1909084dbd7389df88c28cae5ab9b44。
- **视觉判断** 动作观感仍由负责人体验确认。
- **托管** 继续使用 ChatGPT Sites 项目 `appgprj_6b0eba3880888191b768201019def045`。2026-12-01 已测试的部分大陆线路返回 HTTP 403，遇到同类情况时直接交付离线 HTML。[探针记录](https://api.globalping.io/v1/measurements/2GTqBh1cYmS16e4uj00021ba4)
- **回滚** 取前一版标签的源码或附件。[v3.0.2 历史发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v3.0.2)
