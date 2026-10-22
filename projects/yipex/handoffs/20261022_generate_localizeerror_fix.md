# 2026-10-22 · 「生成渠道内容」报 LocalizeError（不是 API 余额）

- 代码：`yipex-growth` main @ `ed13041`（版本未动，仍 0.6.5）
- 起因：负责人截图「服务内部错误：LocalizeError」，并说「我的 api 还有钱啊」。

## 根因（两层）
1. **来源文件名**：2026-09 的老任务证据写在 `evidence/evidence_pack.md`，
   `localize.read_source()` 只认 `evidence/fact_evidence.md` → 第一条就抛「缺少来源文件」。
   全库有 2 个任务属于这种情况（09-18 供应商付款、09-20 多国批量付款）。
2. **错误没传出去**：Web 层把所有非预期异常统一包成「服务内部错误：<类名>」，
   `LocalizeError` 不在已知异常列表里，于是界面只看到类名，看不到「缺哪个文件」。

## 修法
- `localize._read_evidence()`：依次认 `fact_evidence.md` / `evidence_pack.md` / `evidence_snapshot.md`；
  三个都没有时才报错，并把试过的路径写进消息（不拿正文冒充证据）。
- `web.py`：`LocalizeError` → HTTP 400 + 真实原因；不再落入「服务内部错误」分支。
- `qa._banned_zh_claims()`：中文极限词支持**否定语境**——「不对报价或费用作出保证」是免责句，
  旧规则按 `(?<!不)保证` 命中「保证」，把真实公众号稿判成 QA_FAILED。
- 新增 `recheck_qa()` + 界面「重跑校验」：规则修正后按现有内容重跑，不必重新生成；只对未发布内容可用。

## 真数据
- `2026-09-20_跨境贸易企业如何向多个国家批量付款…`：
  X `explain-01`（209 加权字符）/ `answer-01`（224），公众号 `article-01`，三条 `qa.ok`、待人工确认。
  公众号是「重跑校验」从 QA_FAILED 恢复的（不是重新生成）。
- 该篇详情页真实 Chrome 渲染正常，0 console error。

## 验证
- `tests.test_distribution` **122 项 OK**。新增：
  `SourceCompatibilityTests`（历史证据文件名、缺文件报错）、
  `test_disclaimer_with_banned_word_is_not_treated_as_promise`、
  `test_recheck_qa_recovers_a_failed_wechat_record`。

## 遗留
- 另一篇 09-18 的老任务同样已修好读取路径，但**还没有生成内容**（未跑）。
- 公众号「重跑校验」通过后仍进「待审批」，符合公众号一律人工确认的规则。
