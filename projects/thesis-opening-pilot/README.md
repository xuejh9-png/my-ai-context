# 本科毕业论文｜开题前预实验（私有）

**状态：有条件保留选题，尚未正式开题，真实微观数据复现实验待运行。**

本目录独立保存论文前期研究资料及跨 AI 交接，不包含原始 CSV、敏感信息或任何伪造的 Hillstrom 实证结果。

## 从哪里开始
1. [PROJECT_CONTEXT.md](./PROJECT_CONTEXT.md)：研究目标、数据、识别策略、主要风险和可验收标准。
2. [CURRENT_STATUS.md](./CURRENT_STATUS.md)：已验证、未验证、阻塞事项、下一步。
3. [DECISIONS.md](./DECISIONS.md)：用户确认事项与尚未批准的研究建议。
4. [pilot/README_预实验方案.md](./pilot/README_预实验方案.md)：详细研究设计、文献、模型与统计功效说明。
5. [pilot/hillstrom_pilot.py](./pilot/hillstrom_pilot.py)：三处理组完整预实验脚本。
6. [pilot/feasibility_audit.json](./pilot/feasibility_audit.json)：**根据此前汇总统计进行的近似理论计算**，不是真实 CSV 重新估计结果。
7. [handoffs/](./handoffs/)：按日期记录任务、真实测试与留存风险。

## 运行
在 `pilot` 目录：

```bash
pip install -r requirements.txt
python hillstrom_pilot.py --download --out pilot_results
```

如自动下载不可用，手动提供 `hillstrom.csv` 后运行 `python hillstrom_pilot.py --csv hillstrom.csv --out pilot_results`。

**切记：**这段程序已经在合成测试数据上完成端到端运行，但真实 Hillstrom CSV 尚未在本次任务中完整下载与执行。不可把合成测试结果放进毕业论文。

## 数据隐私
此项目放在 Private GitHub 仓库 `xuejh9-png/my-ai-context` 内。任何后续迁移或分享均需重新核验目标仓库权限。
