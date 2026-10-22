# 智慧家 — 2026-10-22 外部研究笔记

> 研究主题：从 GitHub 电视极简桌面到 2022 美规奔驰 GLS 450，判断方法是否可迁移。公开资料按本次查阅时点记录，未来版本、型号及适配情况可变化。

## A. 电视极简桌面参考项目

### 1. cleanyourtv — 高概率是用户提到的火热项目，但未获用户链接确认
- 地址：https://github.com/Gathin23/cleanyourtv
- README 记载：作者 2026-10-17 因改造父母的电视发布演示；10-19 从 `tv-vibehack` 更名为 `cleanyourtv`。
- 核心机制：电视已有 Android Debug Bridge（ADB）；经用户开启调试并授权后，备份应用与设置 → `pm disable-user` 停用可选择的预装/推荐组件 → 安装一个极简 Launcher；无需 root，目标是可以恢复。
- **不是普适的“任意固件破解”**：依赖 Android/Google TV 提供的调试、包管理和应用安装能力。没有这些接口就不能直接照搬。
- 本次核查链接：https://github.com/Gathin23/cleanyourtv

### 2. Aerial — 国产安卓电视极简桌面参考
- 地址：https://github.com/pengchujin/aerial-tv
- README 描述：基于 Android TV，经 ADB 安装/接管，替代杂乱推荐桌面，并提供恢复流程；说明不支持三星 Tizen、LG webOS、华为鸿蒙智慧屏等非适用平台。
- 启示：轻量改造通常是**在现有系统之上添加一个可回退的 Launcher**，而非从零构建操作系统。

## B. 奔驰车型与迁移边界

- 奔驰官方 MY2022 美国 GLS 资料：https://media.mbusa.com/news/2022-mercedes-benz-gls-suv-quick-reference-guide
- 已确认配置层级：MBUX、12.3 英寸中控与 Apple CarPlay / Android Auto。
- 未确认：用户实车是否有可工作的有线 CarPlay 入口、车机软件分支、是否曾经改装或禁用功能。
- 核心差异：**CarPlay 是手机投屏/受限交互接口，不等于车机提供 Android 的 ADB 或允许安装任意 Launcher**。
- 没有可信资料证明用户这台 MBUX 能运行 `cleanyourtv` 或 `aerial-tv` 的脚本。不要在车机上照抄 `pm disable-user`、刷机、固件修改或车辆总线操作。
- 第一阶段仅允许安全、可逆、非侵入的信息娱乐路径研究；座椅与安全相关控制继续交给原厂系统。

## C. 手机互联转换器：不要混淆不同 SKU

- CarlinKit 官方产品列表：https://cn.carlinkit.com/products.html
- 注意：官方列表将 **X1HI/X2HI** 描述为“有线 CarPlay 转无线 HiCar，支持华为/荣耀”，**不能据此宣称它一定支持 vivo/ICCOA**。
- 另一个厂商官方产品页 **AutoKit Link CHI X2_B** 明确表述“有线 CarPlay → 无线 HiCar / 无线 ICCOA”，支持采用 JoviInCar 的 vivo/iQOO（以实际型号、手机系统版本和固件为准）：https://autokit.com/zh/products/229
- 即使厂商标称支持双协议，也**不等于**两部手机同时在车时自动选主、蓝牙音乐和导航播报完美共存、原厂倒车影像切换已获实车验证。
- 协议转换盒主要解决链路，UI 往往仍由 HiCar/JoviInCar 客户端控制；购买盒子不自动获得任意自定义车机桌面权限。

## D. 研究价值判断

**更有价值的问题是“封闭设备可逆软件定制的接口与权限边界”**，而不是“能不能装个安卓盒子”。后续研究应围绕接口证据、对照项目机制、用户体验差异、实车非侵入测试、回滚与风险展开。

结论：可迁移的是“评估开放入口 → 可逆改造 → 用户体验实测”的**方法论**，不是电视的 ADB 指令。当前 **PAUSED**。
