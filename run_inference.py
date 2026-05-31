import argparse
import json
from pathlib import Path

import torch
from transformers import AutoModel, AutoModelForCausalLM, AutoTokenizer


def load_prompts(path: Path):
    with path.open("r", encoding="utf-8") as f:
        prompts = json.load(f)
    if not isinstance(prompts, list):
        raise ValueError("prompts.json must contain a list")
    return prompts


def load_model(model_path: str):
    tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
    try:
        model = AutoModelForCausalLM.from_pretrained(
            model_path,
            trust_remote_code=True,
            torch_dtype="auto",
            low_cpu_mem_usage=True,
        ).eval()
    except Exception:
        model = AutoModel.from_pretrained(
            model_path,
            trust_remote_code=True,
            torch_dtype="auto",
            low_cpu_mem_usage=True,
        ).eval()
    return tokenizer, model


def generate_answer(tokenizer, model, prompt: str, max_new_tokens: int) -> str:
    if hasattr(model, "chat"):
        response, _history = model.chat(tokenizer, prompt, history=[])
        return str(response).strip()

    messages = [{"role": "user", "content": prompt}]
    if hasattr(tokenizer, "apply_chat_template"):
        text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    else:
        text = prompt

    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            temperature=0.0,
        )

    new_tokens = output_ids[0][inputs["input_ids"].shape[-1] :]
    return tokenizer.decode(new_tokens, skip_special_tokens=True).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-path", required=True, help="本地模型目录，如 /mnt/data/Qwen-7B-Chat")
    parser.add_argument("--model-name", required=True, help="结果中记录的模型名称")
    parser.add_argument("--prompts", default="prompts.json")
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-new-tokens", type=int, default=300)
    args = parser.parse_args()

    prompts = load_prompts(Path(args.prompts))
    tokenizer, model = load_model(args.model_path)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", encoding="utf-8") as f:
        for item in prompts:
            prompt = item["prompt"]
            print(f"=== {args.model_name} / {item['id']} ===")
            print(prompt)
            answer = generate_answer(tokenizer, model, prompt, args.max_new_tokens)
            print(answer)
            print()
            record = {
                "model": args.model_name,
                "prompt_id": item["id"],
                "prompt": prompt,
                "answer": answer,
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Saved results to {out_path}")


if __name__ == "__main__":
    main()
