# 2026-10-22 · 「去处理」点了没反应

- 代码：`yipex-growth` main @ `49d4b08`（版本未动，仍 0.6.5）
- 起因：负责人点首页待办的「去处理」，页面毫无反应。

## 根因
待办卡片的 `data-v4-goto` 直接用了后端给的业务名 `distribution`，
而前端 `showView()` 只接受导航名（home/content/dist/data/platform/settings），
名字对不上时**静默回落到首页** —— 负责人本来就在首页，所以看起来是按钮失效。

## 修法
- 后端 `overview()` 的待办 action 统一发合法页面名 `dist`。
- 前端 `data-v4-goto` 处理器加历史值映射：
  distribution/dist→dist，content/review→content，platform/platforms→platform，website→dist。
- 新增测试 `test_todo_actions_point_to_real_views`：所有待办 action 必须在合法集合内，
  防止以后再加待办时又写出一个不存在页面名。

## 验证
- 真实 Chrome：首页点第一个待办「去处理」→ `location.hash` 从 `#home` 变 `#dist`，
  `#v4-dist` 激活、列表已渲染、console error 0。
- `tests.test_distribution` **123 项 OK**。

## 备注
`showView()` 对未知页面名回落首页是**保护性设计**（避免整页空白），这个保留；
问题在于调用方给了它不认识的名字。以后新增入口一律对齐 NAV 里的页面名。
