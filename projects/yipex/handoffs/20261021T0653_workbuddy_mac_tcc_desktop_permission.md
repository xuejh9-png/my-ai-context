# 2026-10-21 · Mac 反复请求「桌面文件夹」权限（yipex-growth#13）

- 执行：WorkBuddy（本机真机）
- 代码：`yipex-growth` `main` @ **268f806**
- 版本：内容工厂 0.6.2 → **0.6.3**，`.app` 已重打包
- 结论：**根因确认并已修复；TCC 记录已从 cdhash 变为稳定签名身份**

## 根因

`~/Library/Application Support/com.apple.TCC/TCC.db` 的 `access` 表中，
`kTCCServiceSystemPolicyDesktopFolder` 对 `tech.yipex.content-factory` 记录的是
`csreq = cdhash H"c973b26b…"` —— **认的是「某一次编译出来的二进制」，不是「这个 App」**。

`build_mac_app.command` 此前**没有签名步骤**：`swiftc` 只给临时签名，
bundle 签名结构本身是坏的（`Info.plist=not bound`、`Sealed Resources=none`，
`codesign --verify --strict` 直接失败）。同一源码两次编译哈希就不同
（实测 `eb4eaba7…` vs `6ab155c9…`，编译器写入了构建 UUID），
所以每重打包一次，系统就把 App 当成另一个程序，重新问一次。

安装位置（桌面）**不是根因**，它只决定"会不会走到这道授权"——工厂目录在桌面上，
读它必然要过 TCC。因此搬家解决不了"反复"，只能让身份稳定。

## 改动（只碰打包与 App 外壳）

| 文件 | 改动 |
| --- | --- |
| `build_mac_app.command` | 新增签名阶段：固定证书签整个 bundle（`--identifier tech.yipex.content-factory`）+ `codesign --verify --strict` + 打印「签名身份要求」；无证书回退临时签名并明说降级后果 |
| `mac/创建本地签名证书.command` | 新增。一次性生成「YiPex Local Code Signing」自签名证书装入登录钥匙串，私钥仅授权 `/usr/bin/codesign`；重复执行安全 |
| `mac/main.swift` | 新增 `isPermissionDenied()`：目录存在但列不出内容 ⇒ 判为授权被拒；`resolveFactory()` 返回 `(路径, 被拒绝的候选)`；被拒时给「系统设置 → 隐私与安全性 → 文件与文件夹」步骤，不再误报「目录被挪走了」；日志记录 `工厂目录：…` / `读取工厂目录被系统拒绝…` |
| `Info.plist`（打包生成） | 增加 `NSDesktopFolderUsageDescription` |
| `VERSION` / `README.md` / `CHANGELOG.md` / `docs/20261021_TCC_DESKTOP_PERMISSION_HANDOFF.md` | 版本与文档同步 |

未触碰：官网代码、CRM/飞书字段、`factory.db` 三表、发布门禁、Python 业务代码。

## 证据（本机真实执行）

| 验证项 | 结果 |
| --- | --- |
| 两次重打包的签名身份 | 二进制 `58c31a87…`→`c749d297…`（不同）；身份要求完全相同：`identifier "tech.yipex.content-factory" and certificate root = H"6006f95b…"` |
| 用上一次的身份要求校验新包 | `codesign -v -R` exit 0 |
| 冷启动（服务 + 界面） | 0.6.3 / pid 81275 / 页面加载成功 / 未弹窗 |
| 连续 3 次关掉重开 | 3 条 `已有实例在 4180`，均正常加载；TCC 记录时间未变 |
| 再重打包后冷启动 | 二进制 `c749d297…`→`cad81d7c…`；pid 81493、0.6.3、加载成功；TCC 记录仍为 14:48:09 ⇒ 未重新授权 |
| 回归 | `tests.test_web_website` 3 项 OK |

TCC 现记录（稳定身份）：

```
identifier "tech.yipex.content-factory" and certificate root = H"6006f95b9d940b0d7bea176e4b1aa7bbd6044b4f"
```

## 遗留 / 未验证

- **未验证**：点「不允许」后的界面引导（需真关授权；按 Issue 要求未执行 `tccutil reset`）。
- **未验证**：全新机器首次弹窗是否带新增说明文字（本机已有记录，未复现首次弹窗）。
- **已知边界**：证书随登录钥匙串；换机 / 重置钥匙串需重跑证书脚本并允许一次，
  期间重打包会退回临时签名（能用，但会重新"每打包一次问一次"）。
- **未做**：把项目搬出桌面。不是本案根因，且涉及 900+ 文件迁移与路径改写，风险大于收益。

## 回滚

- 代码：`git revert 268f806`；
- App：`./build_mac_app.command` 重新打包即可（源码可再生，不依赖旧包）；
- 证书：钥匙串访问 → 搜 `YiPex Local Code Signing` → 删除；删除后退回临时签名。
