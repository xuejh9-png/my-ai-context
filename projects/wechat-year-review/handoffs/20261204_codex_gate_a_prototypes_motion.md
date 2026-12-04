# ECHO / 回声 · 三套开场动效

2026-12-04，VERIFIED。本地样刊选择页、三个年度首页与三个故事首章的原画可自动循环播放。A 的卫星在星球前后绕行，B 的银杏从胶带固定处轻摆，C 的湖面倒影随水纹闪动。桌面、窄屏和独立离线入口均实测。视觉方向仍由负责人选择。

| 版本与交付 | 实际记录 |
| --- | --- |
| Context revision pinned | `a6eafe72e42eddc149da465cb3ce253a616b8560`，开工执行 `git pull --ff-only origin main`。 |
| 产品仓库 | 沿用上一条 handoff 的本机 `outputs/ECHO`，分支 `main`，进场为 `8364668d61a40ef61f5f67187b39c0b4dbbd036e`。 |
| 被测源码 | `8eee7bf2b264944f906dbcf241b3bca1b7f54d67`。交付 HEAD 为 `b4c226f5f344ebfbd8e7db606a75c380c39ba01f`，相对被测提交仅含实拍与验证资料。 |
| 离线成品 | `dist/index.html`，SHA-256 `ddd528d5fb5f6592c67c4a8aeaeda351a4fc48e0b0801f0b16d18ae7a0b2bafa`，三份中文快捷入口仍可直接打开。 |
| 合成数据 | seed 20261204，模型 SHA-256 `937eb6eedbad71c83c9a3b15af69751d467a9b33c060e261a31f0f5306ef35c6`。所有截图和测试均使用合成数据。 |
| 同步范围 | 本私有上下文仓库追加这一条交接。产品代码、实拍和测试结果保存在本机产品仓库，产品无远端，状态 NOT_DEPLOYED。 |

动效复用原有绘图、纹理和月量映射。选本页支持统一暂停，单本在画幅内可暂停和继续，刷新能保留本次会话的暂停选择。开启系统减少动态效果时显示静态封面，可以主动播放。移出视口、切出标签会停止绘制。

## 实测

- 从被测提交执行 `git archive`，在空目录依次运行 `pnpm install --offline --frozen-lockfile`、`pnpm run build`、`pnpm test`。四个 HTML 与本机交付文件逐字节一致，数据测试为 7 PASS、0 FAIL。
- `node tests/browser.mjs --out docs/qa/cover-regression.json` 为 213 PASS、0 FAIL，失败 ID 集合与上一轮同为空。覆盖四个视口、故事与来源、人物筛选、收藏、导航、触屏、分享及可访问性。
- `node tests/cover-motion.mjs docs/qa/cover-motion.json` 为 13 组全部通过，实际检查 28 个动态绘图状态，外部 HTTP(S) 请求与页面异常均为空。桌面及 390 像素手机视口验证选本、首页与首章，也验证 320 像素稀疏样本、离屏暂停及恢复、系统减少动效和键盘播放。
- 本机带窗口的 Chrome 158 在同一窗口切换到另一个标签后原页报告 hidden。三幅画之间相隔 800 ms 的两次帧采样均相同，回到原页三幅均继续播放。记录在 `docs/qa/cover-visibility.json`。
- 用实际渲染画面重拍桌面与手机的首页和首章共 12 张，已更新原有截图入口。选择页 1042×413 的同屏动态实录为 300 帧、24 秒，位于 `docs/design/cover-motion.webp`。可查看 `docs/design/index.html` 和 `docs/qa/summary.md`。
- 迭代中 M04 实测 320 像素时新增播放按钮使顶栏右边缘到达 327 像素。将单本开关移入画幅后，原宽度断言及三种窄屏首页均通过。M03 先前因连续两次模拟系统偏好被浏览器合并而超时，改为等待浏览器处理第一次偏好变更，恢复静态原帧的逐字节断言通过。

## 验收与恢复

- 审查状态 REVIEW_OPTIONAL。本次为可逆的局部动效调整，由实施方在真实浏览器复核，未另作独立视觉评分。
- 待确认的是负责人的动效观感。实体手机耗电、跨浏览器和云端 CI 为 NOT VERIFIED。当前 Chrome 合成范围内没有已确认未修复缺陷。
- 需要撤销时，在产品仓库依次执行 `git revert b4c226f5f344ebfbd8e7db606a75c380c39ba01f`、`git revert 8eee7bf2b264944f906dbcf241b3bca1b7f54d67`，再执行 `pnpm run build`。上下文记录可对相应新增提交普通 revert。
