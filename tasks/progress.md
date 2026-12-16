# 学习进度记录

> 每次学习结束追加一条，**最新的写在最下面**。
> 用户自己写，或者由编程 agent 按 AGENTS.md 第 7 节写。派单 agent 每晚读最后几条，调整第二天的任务卡。
> 如实记录：没完成就写没完成。

## 记录格式

```
### YYYY-MM-DD · W? · 任务卡标题
- 完成情况：全部 / 部分 / 没做
- 已完成步骤：1, 2, 4
- 未完成步骤及原因：
- 实际时长：? 小时
- 交付物：（文件路径 / commit）
- 卡点：
- 面试追问及表现：（问题 → 答得好 / 一般 / 答不上）
- 记录人：本人 / Claude Code / Kiro / ……
- 需要调整：（希望明天的任务卡怎么改）
```

---

## 记录

（从这里往下追加）

### 2026-12-16 · W0 · 任务卡 2026-12-17（本地 Ollama + hello_llm.py）
- 完成情况：部分
- 已完成步骤：1, 2, 3, 4, 5, 6
- 未完成步骤及原因：7 未做（temperature 0/1 各 3 次对比与两句结论）
- 实际时长：未填
- 交付物：D:/projects/test_llm/hello_llm.py（.venv：Python 3.14.11 + openai 3.71.0）
- 卡点：验收未过——① 运行未输出回答内容；② 耗时打印 0.0（用 created_at/completed_at 秒级相减）；③ 第 8 行硬编码 OPENAI_API_KEY="sk-test"，未用 LLM_API_KEY（用户/系统环境变量均未设置）；④ 步骤 7 未做
- 面试追问及表现：待回答
- 记录人：学习派单员
- 需要调整：先修上述 3 项并补步骤 7，再复核

### 2026-12-16 · W0 · 任务卡 2026-12-17（第 2 轮复核）
- 完成情况：部分
- 已完成步骤：1, 2, 3, 4, 5, 6（修复已确认）、7（已给出 temperature 0/1 观察结论）
- 未完成步骤及原因：脚本实跑报错未通过——`hello_llm.py` 第 53 行 `time.perf_counter - start_time` 漏写调用括号 `()`，`TypeError: unsupported operand type(s) for -: 'builtin_function_or_method' and 'float'`，退出码 1
- 实际时长：未填
- 交付物：D:/projects/test_llm/hello_llm.py（仅此 1 个文件；无 .gitignore、未 git init）
- 卡点：修复引入语法/调用级回归，回答内容/usage/耗时均未打印；已确认 `LLM_API_KEY` 在 Machine 级环境变量为 SET、代码无明文 Key
- 面试追问及表现：待回答（上一轮 2 题未作答）
- 记录人：学习派单员
- 需要调整：修正第 53 行后直接重跑 `python hello_llm.py`，把完整输出回传复核

### 2026-12-16 · W0 · 任务卡 2026-12-17（第 3 轮复核：验收通过）
- 完成情况：全部
- 已完成步骤：1, 2, 3, 4, 5, 6, 7
- 未完成步骤及原因：无
- 实际时长：未填（次日回填；v3 实跑全程 14 分 5 秒 / 6 次请求）
- 交付物：D:/projects/test_llm/hello_llm.py；运行输出（exit 0）：t=0 三次 output_tokens=2731 一致；t=1 三次 output_tokens=1945 / 1741 / 601；input_tokens=15；Run time 186.69 / 201.74 / 182.50 / 122.65 / 110.74 / 39.11 s
- 验收对照：回答内容 ✅｜input/output token ✅｜耗时（perf_counter）✅｜无明文 Key + `LLM_API_KEY` 走环境变量 ✅｜temperature 结论 ✅（t=0 稳定但锁定单一解读，t=1 发散且有一次答到 LLM 语境）
- 卡点：无阻塞。观察项：① 模型把 "token" 多解读为区块链代币（提示词缺语境）；② "一句话"却输出 2731 tokens，含 qwen3 思考 token，拉长耗时；③ `time_usage`（created_at−completed_at）恒 0.0，可删或忽略
- 面试追问及表现：2 题待补答
- 记录人：学习派单员
- 需要调整：无；已派 `tasks/2026-12-18.md`（W0 第 2 天）
