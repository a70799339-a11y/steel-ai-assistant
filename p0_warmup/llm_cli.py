import argparse
from io import TextIOWrapper
import json
import os
import time
from typing import cast
from datetime import datetime, timezone
from openai import OpenAI

def init_log(log_file: str= "p0_warmup/logs/usage.jsonl")-> TextIOWrapper:
    dir_ = os.path.dirname(log_file)
    os.makedirs(dir_, exist_ok=True)
    return open(log_file, "a+")

log_stream = init_log()

# LLM Url
BASE_URL = "http://127.0.0.1:11434/v1"

def register_argparse() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description='LLM CLI')

    _ = parser.add_argument('--prompt', required=True, help='promat')
    _ = parser.add_argument('--temperature', type=float, default=0.7, help='temperature')
    _ = parser.add_argument('--top-p', type=float, default=1.0, help='top-p')
    _ = parser.add_argument('--max-tokens', type=int, default=512, help='max tokens')
    _ = parser.add_argument('--model', type=str, default="qwen3:8b", help='model')
    _ = parser.add_argument('--stream', action='store_true', default=False, help='stream')

    return parser

def LLM(prompt: str, temperature: float = 0.7, top_p: float = 1.0, max_tokens: int = 512, model: str = "qwen3:8b", stream: bool = False, max_run=3):
    ts = datetime.now(timezone.utc).isoformat()
    start_time = time.perf_counter()
    client = OpenAI(
        api_key=os.environ.get("LLM_API_KEY"),
        base_url=BASE_URL,
    )

    response = client.responses.create(
        input=prompt,
        temperature=temperature,
        top_p=top_p,
        max_output_tokens=max_tokens,
        model=model,
        stream=stream
    )

    # 汇总信息
    prompt_tokens = 0
    completion_tokens = 0
    total_tokens = 0
    first_token_s = 0
    # prompt_tokens / completion_tokens / total_tokens / elapsed_s
    # 流式时再加 first_token_s
    text: str = ""
    if stream: # 流式输出
        chunks = []
        for event in response:
            # responses API 流式事件处理
            if event.type == "response.output_text.delta":
                if first_token_s == 0:
                    first_token_s = time.perf_counter() - start_time
                chunks.append(event.delta)
                print(event.delta, end="", flush=True)
            elif event.type == "response.completed":
                usage = event.response.usage
                prompt_tokens = usage.input_tokens
                completion_tokens = usage.output_tokens
                total_tokens = usage.total_tokens
        text = "".join(chunks)
        #print(text)
    else:
        text = response.output_text
        usage = response.usage
        prompt_tokens = usage.input_tokens
        completion_tokens = usage.output_tokens
        total_tokens = usage.total_tokens
        #print(text)
    
    if not text and completion_tokens == max_tokens:
        print("警告：输出被 max_tokens 截断（可能全是思考 token）")

    elapsed_s = time.perf_counter() - start_time

    log_data = {
        "ts": ts,
        "model": model,
        "user-input": prompt,
        "output_text": text,
        "temperature": temperature,
        "stream": stream,
        "top-p": top_p,
        "max-tokens": max_tokens,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": total_tokens,
        "elapsed_s": round(elapsed_s, 4),
    }
    if stream:
        log_data["ttft_s"] = round(first_token_s, 4)

    log_stream.write(f"{json.dumps(log_data, ensure_ascii=False)}\n")
    return

if __name__ == "__main__":
    parser = register_argparse()
    args = parser.parse_args()

    prompt = cast(str, args.prompt)
    temperature = cast(float, args.temperature)
    top_p = cast(float, args.top_p)
    max_tokens: int = cast(int, args.max_tokens)
    model = cast(str, args.model)
    stream = cast(bool, args.stream)

    print(f"prompt: {prompt}")
    print(f"temperature: {temperature}")
    print(f"top-p: {top_p}")
    print(f"max_tokens: {max_tokens}")
    print(f"model: {model}")
    print(f"stream: {stream}")

    LLM(prompt, temperature, top_p, max_tokens, model, stream, 3)

    log_stream.close()