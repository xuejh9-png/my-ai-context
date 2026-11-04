# 2026-11-04 · ChatGPT → 官网首页合规风控 Section 需求交接

## 当前结论

**状态：PROPOSED / FACT_APPROVAL_BLOCKED / NOT_DEPLOYED**

用户本轮确认：只在现有 YiPex 官网首页新增一个「合规资质与多层风险管理」Section；美国/加拿大 MSB 注册双栏 + L3 合规与风控（AML/KYT，TAX 待确认）+ 企业级控制。**本轮为需求总结并交 GitHub Agent 实施，不代表代码修改、上线或新的长期合规事实已经确认。**

工程执行任务：**[yipex-website Issue #11](https://github.com/xuejh9-png/yipex-website/issues/11)**。详细规格、文案候选、合规边界、文件范围、验收条件和禁止事项以该 Issue 为准。

## 版本与源证据

- 开工读取的 Context Hub main：`98fae503b479357788eeb2fd2fad72c3b77b0313`。
- 开工读取的官网仓库 main：`d9876867befee5ebe91fe75eca2c8960749fb023`，**未修改此仓库源码**。
- 当前仓库只追加本交接文档；官网真实代码和浏览器运行状态无变动。
- 核对的源代码：`src/components/home-v73.mjs` 的 `trust(c)` 函数已存在，但 `homeV73(c)` 当前并未调用；可优先复用，建议插入 `networkV73(c)` 与 `finalV73(c)` 之间。
- 现行品牌来源：`projects/yipex/brand/README.md`（V1.1，D-076；旧 VI v0.3 废止）。
- 现行官网公开口径：D-074 **仅 USDC**，不允许在新首页模块加入 USDT/Tether。

## 待批准的关键事实

1. 美国 FinCEN MSB 注册的具体法律实体/编号/官方登记状态。
2. 加拿大 FINTRAC MSB / FMSB 的具体法律实体、注册类别/编号/官方状态。
3. TAX 工具的准确产品/税务合规能力范围，以及 AML/KYT、贸易背景审查、权限审批的可公开描述。
4. 正式上线前的负责人 + 合规审查；不得借预览版直接发布未经核验的资质与绝对安全声明。

MSB 应称 **Registration**，不是监管部门颁发的经营牌照、监管安全背书。不承诺“钱包绝对干净”“零风险”“永不冻结”。

## 真实执行/验证状态

- Github 仓库和文件：**已通过 GitHub 连接器只读检查**。
- 官网源码写入：**未执行**。
- 本机文件/工作树检查：**未执行**（未访问用户 Mac）。
- Build / Verify / Audit：**未运行**。
- 浏览器 QA / Mobile QA：**未运行**。
- CI：**未检查，也不宣称通过**。
- 正式部署：**NOT_DEPLOYED**；线上 SHA：**UNKNOWN**。
- 成功定义：Agent 以 Issue #11 实现独立分支与预览，完成真实构建、双语和移动端验收；在负责人批准前不得合并/生产上线。

## 风险、下一步与回滚

- 风险：如果将“美国/加拿大 MSB 已注册”直接写成完全核验的官网结论，会误把业务描述当作监管证据；未核验时必须阻止生产公开。
- 下一步：Codex/WorkBuddy 读取 Issue #11、最新工作树和官网 AGENTS，完成最小差异实现、测试和 Draft PR；合规待确认与设计实现可并行推进。
- 回滚：本次只有 Issue 与新增 handoff 文档，无官网代码变更；若任务被撤销，可关闭 Issue 并通过普通 Git revert 撤销本 handoff 提交（不得强推）。
