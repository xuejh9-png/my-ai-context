# X5 全量基础表审计交接（2026-10-29）

任务：https://github.com/xuejh9-png/my-ai-context/issues/11

- Context revision pinned：`39ff70f8204c6d0c3075b306cbe7fd9aef539736`（实际读取远端发布材料）。原本地 main HEAD 为 `59ba35828a9db2ee2ce910299edc614d0f3a285a`；git pull --ff-only 因旧轮未提交修改拒绝合并，STALE/CONFLICT。未清除、stash 或覆盖旧成果。
- 本次在远端已 fetch 版本的独立 worktree、分支 `codex/x5-data-audit` 实施；首次 managed worktree 创建因 partial clone 缺失对象失败，git archive origin/main 取得对象后重试成功。不是第二份长期正式项目。
- 修改前 SHA：`39ff70f8204c6d0c3075b306cbe7fd9aef539736`。
- 被测源码及审计提交 SHA：`5c419ea722cc7dfd091faa2b489db86e6d7186e9`。以下命令在该提交上重新实跑，两个退出码均为 0，最后 handoff 提交只新增本文件。
- 范围：x5 下报告、复现步骤、依赖、两份脚本和小型汇总；同项目 README / CURRENT_STATUS。未修改决策、其他项目、旧 pilot 或真实客户原始记录。
- 风险：ROUTINE；REVIEW_OPTIONAL；未使用独立 Agent 审查。独立 CSV 解析器和公式复算不是独立审查者。

## 真实命令与输出

```sh
/Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python projects/thesis-opening-pilot/x5/scripts/audit_x5.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --out-dir /tmp/x5-audit-pinned
/Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python projects/thesis-opening-pilot/x5/scripts/verify_audit.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --results /tmp/x5-audit-pinned
```

```text
PASS 9 deterministic checks; labeled=200039, clients=400162, join=100%
                    n  purchases      rate
treatment_flg
0              100058      60363  0.603280
1               99981      63639  0.636511
DESCRIPTIVE difference=3.323084 pp; SE=0.216934 pp; CI=[2.897901,3.748267] pp
quality_labeled: {"n": 200039, "age_min": -7491, "age_max": 1852, "age_outside_0_100": 577, "age_outside_0_100_rate": 0.0028844375346807373, "gender_counts": {"U": 92832, "F": 73696, "M": 33511}, "gender_U_rate": 0.464069506446243, "dates": {"first_issue_date": {"missing": 0, "parse_fail_nonnull": 0, "min": "2017-04-04 18:24:18", "max": "2019-03-15 21:44:14"}, "first_redeem_date": {"missing": 17546, "parse_fail_nonnull": 0, "min": "2017-04-11 09:42:20", "max": "2019-11-20 01:14:10"}}, "redeem_before_issue": 245}
assignment: {"demographics": {"auc": 0.49943197769631437, "bootstrap_95_ci": [0.49511128035332497, 0.5044770942180605], "n_train": 140027, "n_test": 60012, "iterations": [2], "note": "Weak predictive performance does not prove randomization or exclude unmeasured confounding."}, "with_unverified_dates": {"auc": 0.5029955376999401, "bootstrap_95_ci": [0.49848664311834073, 0.5077935666689646], "n_train": 140027, "n_test": 60012, "iterations": [4], "note": "Weak predictive performance does not prove randomization or exclude unmeasured confounding."}}
max_abs_candidate_smd: 0.02344353619492797
STATUS: CONDITIONAL; causal identification BLOCKED
PASS independent csv.DictReader: unique IDs, group counts, event counts, join coverage, rates, difference and SE
labeled=200039 clients=400162 purchases=124002
```

另将 pinned 结果与已提交结果对比：JSON 除 generated_utc 外完全一致；groups.csv 和 candidate_balance.csv 字节一致。git diff --check 通过。本轮断言失败集合为空；无既有失败基线适用。CI 未配置，NOT VERIFIED。全新依赖安装未验证，第二镜像可选校验路径未实测。

## 真实数据与结论

两个压缩包由 scikit-uplift S3 镜像取得，MD5 与其加载器一致；本次不是官方源文件交叉校验。标签 SHA256 `0a218e864a1ec1dfe26e980a082b81d5f46d199c4a6ae32abbaa95265af1c2c7`，客户 SHA256 `bfca1719b862735ae9816ed9bbba6924931c6a4dff761c481efe9addff458429`。全部 200,039 标签和 400,162 客户逐行审计；124,002 购买事件；合并 100%。CONDITIONAL 保留，因果识别 BLOCKED，不进行复杂模型。

## 遗留

- 未验证：随机化实施、干预日与标签窗口、日期处理前性、非遵从/外溢、合法研究及再分发授权、完整 purchases 表、门店/家庭聚类、第二镜像交叉核对。Hugging Face 下载实际以 curl exit 28 失败。
- 待确认：主办方是否能提供协议和字段口径；负责人/导师据此决定保留 X5 或更换数据。
- 已知异常：年龄极端值、兑换日期缺失及逆序。原表未擅自删除或改写。
- 本地原 main 仍有未提交旧轮材料；本次隔离分支不代替解决该工作区冲突，也不宣称原目录已最新同步。

## 下一步与回滚

先补识别证据，再考虑处理前交易聚合及实际配对策略比较的精度评估。PR 保持待审，不合并、不关闭 Issue #11。NOT_DEPLOYED。

回滚：未合并 PR 可关闭并保留原 main；若后续合并，使用普通 git revert 对审计提交及 handoff 提交作反向提交，不能 reset --hard 或强推。原始缓存仅用于复验，属于可删除的本机下载缓存（删除后需重新下载）；不上传原始数据。

补充：完整分支 git diff --check 检出 pandas 表头输出的行尾空格；仅对上述记录中的行尾空格做展示清理，数值和代码不变。清理后完整分支检查通过。此前工作区检查未覆盖未跟踪文件。
