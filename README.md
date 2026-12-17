# steel-ai-assistant

面向制造业场景的 AI Agent 作品集：13 周内完成**设备运维知识库（RAG）**、**工单助手 Agent（LangGraph + MCP）**和**推理部署压测**三个项目，所有指标都来自真实运行。

- **目标岗位**：沙钢集团 AI Agent 开发工程师 / FDE 工程师（制造业方向）
- **项目周期**：2026-12-17 → 2027-03-21（13 周）
- **技术栈**：Python 3.11 + uv · Qdrant · bge-m3 · BM25 + jieba · LangGraph · MCP Python SDK · FastAPI + SSE · Langfuse · vLLM · C++ / Qt 6

## 13 周后简历上要有什么

| 岗位要求（JD 原文要点） | 13 周后的证据 |
|---|---|
| 1 年 AI 智能体项目开发经验 | P1 知识库 + P2 工单 Agent：两个有评测数据的完整项目 |
| Python 工程化、FastAPI、Docker、RESTful | 一个 monorepo，`docker compose up` 一键启动全部服务 |
| RAG 原理与实现、Embedding、向量数据库 | P1：混合检索 + Rerank + 引用 + 80 条评测集 + 消融实验报告 |
| 至少一种 Agent 框架、Agent 编排 | P2：LangGraph 状态图、可中断恢复、人工确认、多 Agent 审核 |
| Function Calling、MCP | P2：自写 MCP Server，暴露 MES / ERP / 知识库工具 |
| 大模型 API 调用调优、Prompt | W2 热身项目 + 全程成本 / 延迟统计 |
| 推动 AI 场景从需求到上线（FDE） | P2 需求文档 → POC → 评估报告 → 演示视频，整套交付物 |
| MES / ERP 对接（加分项） | 模拟 MES / ERP 接口 + 对接风险说明 |
| 模型微调（加分项） | W12 跑通一次 LoRA（可选） |
| 差异化 | P3：vLLM 部署压测报告 + C++ / Qt 车间客户端 |

## 里程碑

| 里程碑 | 时间 | 达标条件 |
|---|---|---|
| M0 环境就绪 | 2026-12-20 | API 能调通，Docker 能跑，仓库已建 |
| M1 P1 完成 | 2027-01-24 | 评测报告有优化前后的指标对比 |
| M2 P2 完成 | 2027-02-21 | Agent 能中断恢复、有 Trace、有任务评测报告 |
| M3 简历 v1 + 首轮投递 | 2027-02-28 | 投出沙钢 FDE / AI Agent 两个岗位 + 2–3 家同类企业 |
| M4 P3 完成 | 2027-03-07 | 压测与成本报告 |
| M5 面试就绪 | 2027-03-21 | 2 场模拟面试，高频题全部过一遍 |

## 仓库结构

```
steel-ai-assistant/
├── AGENTS.md           # AI 编程助手的陪练规则
├── tasks/              # 每日任务卡 + progress.md 学习进度
├── docs/               # 认知笔记、环境记录、需求/评测/压测报告
├── p0_warmup/          # W2 热身：故障描述结构化（流式输出 + JSON 校验）
├── p1_rag/             # W3–W5 设备运维知识库（混合检索 + Rerank + 引用）
├── p2_agent/           # W6–W9 工单助手 Agent（LangGraph + 人工确认 + Trace）
├── mcp_server/         # W7 MCP Server：MES / ERP / 知识库工具
├── mock_systems/       # W6 起 FastAPI + SQLite 模拟 MES、ERP
├── p3_serving/         # W11 vLLM 部署 + 压测脚本
├── qt_client/          # W11 C++ / Qt 6 车间客户端（可选）
├── eval/               # 评测集与评测脚本
└── docker-compose.yml  # W10 一键启动 api / Qdrant / Langfuse / mock_systems
```

> 说明：仓库处于 W0 准备阶段，代码目录从 W2 起逐步填充；当前已有内容为任务卡、环境记录与认知笔记。
> 文档入口：[`docs/w0_env.md`](docs/w0_env.md)（W0 环境差异笔记）、[`docs/w0_reading_notes.md`](docs/w0_reading_notes.md)（llm-master 路线笔记）、[`docs/00_认知.md`](docs/00_认知.md)（LLM 关键词）。
