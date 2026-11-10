# Stage 8｜Bilingual Content Gate 与术语统一

日期：2026-11-10。对应用户批准的中文 V1.2。**编辑内容 Gate 通过；不等于外部法律合规终审或已发布。**

## 冻结源

- 中文原始 V1.2 候选的 blob SHA：d1445493e11212ec250a964d5b574416ada0a096。
- 中文批准稿：06_Approved_Article_ZH.md；blob SHA：a816e32ca3070dcca6448a156fb5af983ef35b80。
- 英文本地化稿：07_Approved_Article_EN.md；blob SHA：15a6a521ec6e7c6d0bcabbc99d45aec6beda6299。
- 原候选和二审保持历史记录，不覆盖。批准稿仅替换审批状态说明，中文正文和引文逐字等价（忽略空白行规范化）；已程序化核对。

## 逐节 Content Parity

| 段落 | 中文论证任务 | 英文对应 | 结论 |
|---|---|---|---|
| 开头与 §1 | 加拿大拟议的银行子公司发行要求；2026-03-26、10-24、11-05 时间线；法律仍未生效，不把法人隔离等于风险归零 | Introduction + §1 | PASS |
| §2 | 足额储备、流动性、赎回、隔离、托管人资格的区别；具体合格资产类别；草案而非现行全球规则 | §2 | PASS |
| §3 | 2023 年 SVB 事件 USDC 33 亿美元/8%，约 0.88 美元时点，FDIC 特殊处置；10 万 USDC × 0.90 教学假设 | §3 | PASS |
| §4 | 2026-10-15 版 Circle 非 EEA USDC Terms；Circle Mint 赎回资格；加拿大草案 §15(1)/(2) 和 §16 | §4 | PASS |
| §5 | USDC 限制/冻结权限；冻结、撤销、返还不同；有条件丧失赎回权；FATF 风险为本框架 | §5 | PASS |
| §6 | 发行赎回 / 钱包链上 / 资金来源合规 / 兑换最终付款四个层次；无 YiPex 产品承诺 | §6 | PASS |
| §7 | 结论：改变技术路径不消除信用、流动性、操作、合规风险 | §7 | PASS |

## 专业术语 Glossary

| 中文 | Approved EN |
|---|---|
| 稳定币法 | Stablecoin Act |
| 拟议法规 / 草案 | proposed regulations / draft regulations |
| 非金融机构子公司 | non-financial institution subsidiary |
| 受联邦监管的金融机构 | federally regulated financial institution |
| 御准 | royal assent |
| 储备资产 | reserve assets |
| 合格托管人 | qualified custodian |
| 资产隔离 | segregation of assets |
| 破产隔离 | bankruptcy remote |
| 按面值赎回 | redemption at par / redeem at par |
| 赎回资格 | redemption eligibility |
| 二级市场价格 | secondary-market price |
| 脱锚 | depeg / loss of peg |
| 冻结 / 限制转账 | freeze / restrict transfers |
| 跨境付款最终入账 | final delivery / beneficiary bank credit (context-specific) |
| 客户尽职调查 | customer due diligence |
| 资金来源 | source of funds |
| 法币兑换 | conversion into fiat currency |

## 已执行的检查与限制

- 7 个 H2 论证段落均对应；英文本地化为原生 B2B Payments 语序，并非逐句机械翻译。
- ZH/EN 两版均保留 [1]–[8] 证据链接，关键数字、日期、例外条件和司法辖区一致。
- 加拿大法律草案与 Circle 私有条款明确区分，冻结不等于撤销或追回；加拿大拟议三工作日赎回要求不等于最终跨境到账保证。
- 不新增 YiPex 牌照、资金隔离、冻结、安全或流动性能力宣传；10 万 USDC 例子始终是假设。
- EN 内容由同一执行者翻译与 QA，属于编辑交叉检查，**未声称独立法务审计**。
- 仍待：公司法务/合规复核（如正式对外要求）、发布时更新法规版本、网站工程部署和 ZH/EN Browser/Mobile QA。

判定：**BILINGUAL_CONTENT_GATE_PASSED_EDITORIAL / LEGAL_SIGNOFF_NOT_VERIFIED / NOT_DEPLOYED**。
