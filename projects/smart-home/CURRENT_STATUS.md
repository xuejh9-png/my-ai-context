# 智慧家 — CURRENT_STATUS

更新时间：2026-10-22  
**状态：PAUSED / DISCOVERY ONLY**  
审查风险：ROUTINE（本次仅增加私有仓库文档，不修改业务代码/车机）。Review：REVIEW_OPTIONAL。  
上下文读取基线（GitHub 远端）：`56884879d938843a66e6551cff3db07f91f7ab16`；本次从 GitHub 连接器直接读取远端，无本地工作树，因此不存在可执行的本地 `git pull`；**不宣称任何本地副本与远端同步**。

## VERIFIED — 本次查证到的事

1. `xuejh9-png/my-ai-context` 是 PRIVATE 仓库，主分支 main；已查阅根目录 `AGENTS.md`。
2. Github 热门候选 `Gathin23/cleanyourtv`（2026-10-17 爆红，10-19 更名）通过 Android ADB 调试接口，先备份应用列表/设置，再停用部分预装组件，并安装极简启动器；可恢复。**无法确认它就是用户亲眼看到的那个项目**。https://github.com/Gathin23/cleanyourtv
3. 另一开源电视项目 Aerial，适配部分国产 Android TV，以 ADB/自定义桌面方式接管，官方 README 明言非 Android 电视系统不适用。https://github.com/pengchujin/aerial-tv
4. 奔驰美国 2022 GLS 官方配置资料确认 MBUX、中控屏与手机互联支持。https://media.mbusa.com/news/2022-mercedes-benz-gls-suv-quick-reference-guide
5. 车载设备供货商官方页显示“有线 CarPlay → 无线 HiCar + ICCOA”的型号（AutoKit Link CHI X2_B），可作为未来比对信息；未在用户车辆上测试。https://autokit.com/zh/products/229

## REPORTED_UNVERIFIED — 用户和聊天中的描述

- 父亲使用 2022 美规 GLS 450；华为和 vivo 手机目前导航麻烦。
- 认为现成盒子交互一般，不愿为无差异的软件桌面另买硬件。
- 当前没有车辆屏幕照片、接口测试、手机系统版本或实车协议日志。

## NOT VERIFIED / BLOCKED

- MBUX 是否有适用于非侵入式 UI 替换的应用入口、开发者模式或 ADB：**未知**。
- “某一款转换盒同时兼容两部指定手机、稳定自动切换并保留音乐”：**未实测，不作保证**。
- 原车有线 CarPlay 在父亲车辆上的实际状态、倒车画面优先级、蓝牙音频共存、方向盘和触摸响应：**未实测**。
- 没有购入任何设备、安装软件、访问车辆系统、运行测试或交付可执行应用。

## 下次恢复研究时先看

1. 用户是否仍然主要想探索“**像电视那样直接定制封闭系统 UI**”，还是仅解决父亲导航；区分研究兴趣与采购。
2. 重新确认对照项目是不是 `cleanyourtv`；同时评估 `aerial-tv` 的技术细节。
3. 只读核实 GLS 车机的 MBUX 代际、开放接口、可逆性与工程安全边界，**不要把电视 ADB 操作直接用于汽车**。
4. 若决定解决实际用车问题，再做驻车状态的手机型号/版本 + 有线 CarPlay + 双设备自动连接 + 音频/原车座椅/倒车影像验收。
5. 满足“有实质体验突破、非侵入、可恢复、投入与收益合理”之后，才考虑 PoC；否则使用成熟方案即可。

**下一行动：等待用户主动继续。**
