# p0_warmup · 本地大模型调参 CLI

> W0 第 4 天第一块砖：把一次性的 `hello_llm.py` 升级成**可复用的命令行调参工具**，打印回答、token 用量和耗时，并把每次调用记成一行 JSON 账 —— 后面的成本 / 延迟实验都靠它记账。

- 入口：`p0_warmup/llm_cli.py`（✅ 可跑）
- 端点：本地 Ollama 的 OpenAI 兼容接口 `http://127.0.0.1:11434/v1`（Responses API）
- 账本：`p0_warmup/logs/usage.jsonl`（本地运行日志，`.gitignore` 已忽略，不入库）
- 入库样例：`p0_warmup/usage.sample.jsonl`

## 环境前提

1. Ollama 在跑；`ollama list` 里有模型（本机：`qwen2.5:3b`、`qwen3:8b`、`qwen3:4b`）。
2. 解释器：`p0_warmup/.venv/Scripts/python.exe`（Python 3.14.11，含 `openai` SDK）。
3. 环境变量 `LLM_API_KEY` 已设置（本地随便一个占位值即可，Windows 系统级已配）；代码里**不写死 Key**，缺失时 SDK 报 `api_key must be set`。

## 运行（⚠️ 必须在仓库根目录执行）

账本路径按仓库根写成 `p0_warmup/logs/usage.jsonl`，所以在别的目录运行会写到「当前目录/p0_warmup/logs」。

```bash
cd D:/projects/steel-ai-assistant
./p0_warmup/.venv/Scripts/python.exe p0_warmup/llm_cli.py --prompt "用一句话解释什么是 token" --temperature 0.7 --max-tokens 120 --model qwen2.5:3b
```

PowerShell 等价写法（把 `/` 换成 `\`）：

```powershell
cd D:\projects\steel-ai-assistant
.\p0_warmup\.venv\Scripts\python.exe p0_warmup\llm_cli.py --prompt "用一句话解释什么是 token" --temperature 0.7 --max-tokens 120 --model qwen2.5:3b
```

加 `--stream` 看逐段输出与首 token 耗时：

```bash
./p0_warmup/.venv/Scripts/python.exe p0_warmup/llm_cli.py --prompt "用一句话解释什么是 token" --temperature 0.7 --max-tokens 120 --model qwen2.5:3b --stream
```

## 参数表

| 参数 | 必填 | 默认值 | 含义 / 说明 |
|---|---|---|---|
| `--prompt` | ✅ | — | 发给模型的内容（单轮，无历史） |
| `--temperature` | | `0.7` | 采样温度：越低越确定（抽取/结构化/评测用 0–0.2），越高越发散（开放生成 0.7–1.0） |
| `--top-p` | | `1.0` | 核采样阈值：只在累计概率前 p 的候选里采样；一般只调 `temperature` 或 `top_p` 之一 |
| `--max-tokens` | | `512` | 输出 token 上限（传给 `max_output_tokens`）；思考型模型要留足，见「已知问题」 |
| `--model` | | `qwen3:8b` | Ollama 里的模型名；**做参数实验建议传 `qwen2.5:3b`**（非思考、快） |
| `--stream` | | 关（`False`） | 开关；打开后逐段打印回答，并在账本里多记 `ttft_s`（首 token 到达时间） |

## 输出样例

```
$ ./p0_warmup/.venv/Scripts/python.exe p0_warmup/llm_cli.py --prompt "用一句话解释什么是 token" --temperature 0.7 --max-tokens 120 --model qwen2.5:3b
prompt: 用一句话解释什么是 token
temperature: 0.7
top-p: 1.0
max_tokens: 120
model: qwen2.5:3b
stream: False
Token 是在网络通信中用于身份验证、授权和数据传输的编码单位。
```

对应的账本行（`p0_warmup/logs/usage.jsonl`）：

```json
{"ts": "2026-12-17T14:02:26.468758+00:00", "model": "qwen2.5:3b", "user-input": "用一句话解释什么是 token", "output_text": "Token 是在网络通信中用于身份验证、授权和数据传输的编码单位。", "temperature": 0.7, "stream": false, "top-p": 1.0, "max-tokens": 120, "prompt_tokens": 34, "completion_tokens": 18, "total_tokens": 52, "elapsed_s": 1.185}
```

流式那次的账本行（多一个 `ttft_s`）：

```json
{"ts": "2026-12-17T14:02:55.518745+00:00", "model": "qwen2.5:3b", "user-input": "用一句话解释什么是 token", "output_text": "Token 在计算机科学中通常指的是用于身份验证、授权或数据分发的小型数据结构或值。", "temperature": 0.7, "stream": true, "top-p": 1.0, "max-tokens": 120, "prompt_tokens": 34, "completion_tokens": 24, "total_tokens": 58, "elapsed_s": 1.9483, "ttft_s": 0.5126}
```

## 账本字段（`usage.jsonl` 每行一个 JSON）

| 字段 | 含义 |
|---|---|
| `ts` | 调用时间，ISO 8601（UTC，`+00:00`） |
| `model` | 模型名 |
| `user-input` | 本次输入 |
| `output_text` | 本次回答（被截断时为空串） |
| `temperature` / `top-p` / `max-tokens` | 本次采样与上限参数 |
| `stream` | 是否流式 |
| `prompt_tokens` | 输入 token 数（对应输入成本） |
| `completion_tokens` | 输出 token 数（对应输出成本；思考 token 也计入） |
| `total_tokens` | `prompt_tokens + completion_tokens` |
| `elapsed_s` | 客户端实测总耗时（秒）；流式在流读完后计算 |
| `ttft_s` | 仅 `stream=true`：发出请求到第一个输出 token 的时间（秒） |

## 已知问题 / 使用注意

1. **思考型模型（qwen3）会吃光输出额度**：思考 token 计入 `completion_tokens` 且先于回答生成。`qwen3:4b` 实测 `max_tokens=120 / 200 / 1024` 时 `output_text` 全为空、`completion_tokens` 恰好等于上限。→ 做参数实验用 `qwen2.5:3b`；坚持 qwen3 就把 `--max-tokens` 给到 2048 以上，并在记录里注明「TTFT 含思考阶段」。
2. **`temperature=0` 不保证逐字相同**：实测两次措辞仍有漂移（数字编码 vs 编码文本单位），属浮点累加/批处理差异。
3. **提示词缺语境会答偏**：「用一句话解释什么是 token」会被 qwen2.5 答成「身份验证令牌」，加上「在大模型应用开发里」可纠偏。
4. 小瑕疵（不影响使用）：`--prompt` 的 help 文案拼成了 `promat`；函数参数 `max_run` 未使用。
5. `logs/` 已由 `p0_warmup/.gitignore` 忽略；**不要**把 `logs/usage.jsonl` 提交进仓库（要展示就复制成 `usage.sample.jsonl`）。
