"""Run dpo.ipynb's DPO training on a Modal GPU instead of a Colab notebook.

Mirrors dpo.ipynb cell-for-cell (same SEED=42 episode split, same make_examples/build_messages,
same LoRA/DPO hyperparameters) so results are directly comparable to the other runs. The only
difference is infrastructure: this runs non-interactively on a rented GPU and returns results
synchronously instead of needing a human to babysit a Colab session.

The SFT adapter (mistral_friends_sft_adapter_v2) is fetched directly from its Drive folder by
file ID at the start of the run and cached on a Modal volume, so no manual download/upload step
is needed -- just make sure that Drive folder is still link-shared (reader) when this runs.

Run:
  modal run scripts/dpo_modal.py
  modal run scripts/dpo_modal.py --max-dpo-train-pairs 1500

This writes results/baseline/mistral_dpo_test_results.json and
results/baseline/mistral_dpo_prompts_and_responses.txt locally, same schema as the SFT run, plus
a results/classifiers/mistral_dpo_training_metrics.json with the DPO trainer's loss history.
"""
import json
import os
import re

import modal

app = modal.App("friends-dpo")

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install(
        "torch",
        "transformers",
        "datasets",
        "accelerate",
        "peft",
        "trl",
        "bitsandbytes",
        "scikit-learn",
        "sentencepiece",
        "protobuf",
        "gdown",
    )
    .add_local_file(
        os.path.join(REPO_ROOT, "data/processed/friends_AB_anonymized.json"),
        "/root/data/friends_AB_anonymized.json",
    )
    .add_local_file(
        os.path.join(REPO_ROOT, "data/processed/friends_AC_anonymized.json"),
        "/root/data/friends_AC_anonymized.json",
    )
)

sft_volume = modal.Volume.from_name("friends-dpo-adapter", create_if_missing=True)
MODEL_ID = "mistralai/Mistral-7B-Instruct-v0.2"
SFT_ADAPTER_DIR = "/sft_adapter/sft_adapter_v2"
SEED = 42
MAX_CONTEXT_TURNS = 6

# File IDs inside the (link-shared, reader) Drive folder
# https://drive.google.com/drive/folders/19Vj7JgIOwQyPLLgKO8BPiG8ndeCTZiYi
SFT_ADAPTER_DRIVE_FILES = {
    "adapter_config.json": "1N3PzHaBab917iFDsJQO6Ny9Pj91eI7Rh",
    "tokenizer_config.json": "12Syko-xX3g0p11VCYIjUnLy_Xu6rICxV",
    "adapter_model.safetensors": "1F05dgjzaH7LsnSGssXOKvdjIrBxLSt-A",
    "chat_template.jinja": "1mmjFaknQj7p5vdXdLIDT-qNM5b69L4LX",
    "tokenizer.json": "1GvnvHRO4yKP2_e3i7PMQbCPemPRDEqj6",
}


def ensure_sft_adapter_downloaded():
    import gdown

    os.makedirs(SFT_ADAPTER_DIR, exist_ok=True)
    expected = set(SFT_ADAPTER_DRIVE_FILES)
    have = {f for f in os.listdir(SFT_ADAPTER_DIR) if os.path.getsize(os.path.join(SFT_ADAPTER_DIR, f)) > 0}
    if expected.issubset(have):
        print(f"SFT adapter already cached on volume at {SFT_ADAPTER_DIR}")
        return
    for name, file_id in SFT_ADAPTER_DRIVE_FILES.items():
        dest = os.path.join(SFT_ADAPTER_DIR, name)
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            continue
        print(f"Downloading {name} from Drive...", flush=True)
        gdown.download(id=file_id, output=dest, quiet=False)
        assert os.path.getsize(dest) > 0, f"{name} downloaded empty -- check the Drive folder is still link-shared"
    sft_volume.commit()


def make_examples(scenes, max_context_turns=MAX_CONTEXT_TURNS):
    examples = []
    for scene in scenes:
        pair = scene["pair"]
        partner = next((p for p in pair if p != "Person A"), None)
        if partner not in {"Person B", "Person C"}:
            continue
        turns = scene["turns"]
        for i, turn in enumerate(turns):
            if turn["speaker"] != "Person A" or i == 0:
                continue
            gold_text = turn.get("text", "").strip()
            if not gold_text:
                continue
            context = turns[max(0, i - max_context_turns):i]
            examples.append({
                "conversation_id": scene["conversation_id"],
                "partner": partner,
                "context": [{"speaker": t["speaker"], "text": t["text"]} for t in context],
                "gold_response": gold_text,
            })
    return examples


def format_turns_masked(turns):
    lines = []
    for turn in turns:
        speaker = "[Other Person]" if turn["speaker"] != "Person A" else "Person A"
        text = re.sub(r"\bPerson [BC]\b", "[Other Person]", turn["text"], flags=re.IGNORECASE)
        lines.append(f"{speaker}: {text}")
    return "\n".join(lines)


def build_instruction(context_turns):
    context_str = format_turns_masked(context_turns)
    return f"""You are generating dialogue as Person A.

Respond naturally as Person A based on the conversation history.
Generate exactly one response from Person A without any speaker label.

CONVERSATION:
{context_str}

Person A:"""


def build_messages(context_turns, assistant_reply=None):
    messages = [{"role": "user", "content": build_instruction(context_turns)}]
    if assistant_reply is not None:
        messages.append({"role": "assistant", "content": assistant_reply})
    return messages


@app.function(image=image, gpu="A10G", volumes={"/sft_adapter": sft_volume}, timeout=3 * 60 * 60)
def run_dpo(max_dpo_train_pairs: int = 1500):
    import random

    import torch
    from datasets import Dataset
    from peft import PeftModel, prepare_model_for_kbit_training
    from sklearn.model_selection import train_test_split
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    from trl import DPOConfig, DPOTrainer

    ensure_sft_adapter_downloaded()

    random.seed(SEED)

    with open("/root/data/friends_AB_anonymized.json", encoding="utf-8") as f:
        scenes_AB = json.load(f)
    with open("/root/data/friends_AC_anonymized.json", encoding="utf-8") as f:
        scenes_AC = json.load(f)

    all_scenes = scenes_AB + scenes_AC
    episode_ids = sorted({scene["conversation_id"] for scene in all_scenes})
    train_ids, test_ids = train_test_split(episode_ids, test_size=0.20, random_state=SEED)
    train_ids, test_ids = set(train_ids), set(test_ids)
    assert train_ids.isdisjoint(test_ids)

    train_AB = [s for s in scenes_AB if s["conversation_id"] in train_ids]
    test_AB = [s for s in scenes_AB if s["conversation_id"] in test_ids]
    train_AC = [s for s in scenes_AC if s["conversation_id"] in train_ids]
    test_AC = [s for s in scenes_AC if s["conversation_id"] in test_ids]

    train_examples = make_examples(train_AB) + make_examples(train_AC)
    test_examples = make_examples(test_AB) + make_examples(test_AC)
    print(f"Train contexts: {len(train_examples)} | Test contexts: {len(test_examples)}")

    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=True,
    )

    tokenizer = AutoTokenizer.from_pretrained(SFT_ADAPTER_DIR)
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    base_model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID, quantization_config=bnb_config, torch_dtype=torch.float16, device_map="auto",
    )
    base_model = prepare_model_for_kbit_training(base_model)
    policy_model = PeftModel.from_pretrained(base_model, SFT_ADAPTER_DIR, is_trainable=True)
    policy_model.config.use_cache = True

    def build_sft_prompt(context_turns):
        return tokenizer.apply_chat_template(
            build_messages(context_turns), tokenize=False, add_generation_prompt=True,
        )

    def generate_with_policy(context_turns, max_new_tokens=80):
        prompt = build_sft_prompt(context_turns)
        inputs = tokenizer(prompt, return_tensors="pt").to(policy_model.device)
        with torch.no_grad():
            out = policy_model.generate(
                **inputs, max_new_tokens=max_new_tokens, do_sample=True, temperature=0.7,
                top_p=0.9, repetition_penalty=1.1, no_repeat_ngram_size=3,
                pad_token_id=tokenizer.eos_token_id, eos_token_id=tokenizer.eos_token_id,
            )
        reply = tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()
        if reply.lower().startswith("person a:"):
            reply = reply[len("person a:"):].strip()
        return prompt, reply

    random.seed(SEED)
    dpo_source_examples = train_examples[:]
    random.shuffle(dpo_source_examples)
    dpo_source_examples = dpo_source_examples[:min(max_dpo_train_pairs, len(dpo_source_examples))]

    policy_model.eval()
    pref_pairs = []
    for i, ex in enumerate(dpo_source_examples):
        prompt, rejected = generate_with_policy(ex["context"])
        chosen = ex["gold_response"].strip()
        if not rejected or rejected.strip() == chosen:
            continue
        pref_pairs.append({"prompt": prompt, "chosen": chosen, "rejected": rejected})
        if (i + 1) % 100 == 0 or i + 1 == len(dpo_source_examples):
            print(f"Built {len(pref_pairs)} pairs from {i + 1}/{len(dpo_source_examples)} contexts", flush=True)

    print(f"Total preference pairs: {len(pref_pairs)}")
    random.shuffle(pref_pairs)
    val_size = max(1, int(0.1 * len(pref_pairs)))
    dpo_val_dataset = Dataset.from_list(pref_pairs[:val_size])
    dpo_train_dataset = Dataset.from_list(pref_pairs[val_size:])
    print(f"DPO train pairs: {len(dpo_train_dataset)} | DPO val pairs: {len(dpo_val_dataset)}")

    dpo_config = DPOConfig(
        output_dir="/tmp/dpo_checkpoints",
        beta=0.1,
        max_length=1024,
        num_train_epochs=1,
        per_device_train_batch_size=2,
        gradient_accumulation_steps=8,
        learning_rate=5e-5,
        lr_scheduler_type="cosine",
        warmup_steps=10,
        fp16=False,
        bf16=False,
        logging_steps=10,
        eval_strategy="steps",
        eval_steps=25,
        save_strategy="steps",
        save_steps=25,
        save_total_limit=2,
        load_best_model_at_end=True,
        report_to="none",
    )

    policy_model.config.use_cache = False
    dpo_trainer = DPOTrainer(
        model=policy_model, ref_model=None, args=dpo_config,
        train_dataset=dpo_train_dataset, eval_dataset=dpo_val_dataset, processing_class=tokenizer,
    )
    dpo_trainer.train()

    dpo_save_dir = "/sft_adapter/mistral_friends_dpo_adapter"
    dpo_trainer.model.save_pretrained(dpo_save_dir)
    tokenizer.save_pretrained(dpo_save_dir)
    sft_volume.commit()
    print(f"Saved DPO adapter to volume: {dpo_save_dir}")

    dpo_trainer.model.eval()
    dpo_trainer.model.config.use_cache = True

    def generate_dpo_response(context_turns, max_new_tokens=100):
        prompt = build_sft_prompt(context_turns)
        inputs = tokenizer(prompt, return_tensors="pt").to(dpo_trainer.model.device)
        with torch.no_grad():
            output = dpo_trainer.model.generate(
                **inputs, max_new_tokens=max_new_tokens, do_sample=True, temperature=0.7,
                top_p=0.9, repetition_penalty=1.1, no_repeat_ngram_size=3,
                pad_token_id=tokenizer.eos_token_id, eos_token_id=tokenizer.eos_token_id,
            )
        generated_tokens = output[0][inputs["input_ids"].shape[1]:]
        response = tokenizer.decode(generated_tokens, skip_special_tokens=True).strip()
        if response.lower().startswith("person a:"):
            response = response[len("person a:"):].strip()
        return prompt, response

    dpo_results = []
    for i, example in enumerate(test_examples):
        prompt, generated = generate_dpo_response(example["context"])
        dpo_results.append({
            "conversation_id": example["conversation_id"],
            "actual_partner": example["partner"],
            "prompt": prompt,
            "context": example["context"],
            "gold_response": example["gold_response"],
            "generated_response": generated,
        })
        if (i + 1) % 25 == 0 or i + 1 == len(test_examples):
            print(f"Generated {i + 1}/{len(test_examples)} responses", flush=True)

    return {
        "dpo_results": dpo_results,
        "n_train_pairs": len(dpo_train_dataset),
        "n_val_pairs": len(dpo_val_dataset),
        "log_history": dpo_trainer.state.log_history,
    }


@app.local_entrypoint()
def main(max_dpo_train_pairs: int = 1500):
    out = run_dpo.remote(max_dpo_train_pairs=max_dpo_train_pairs)
    dpo_results = out["dpo_results"]

    results_dir = os.path.join(REPO_ROOT, "results/baseline")
    os.makedirs(results_dir, exist_ok=True)
    json_path = os.path.join(results_dir, "mistral_dpo_test_results.json")
    txt_path = os.path.join(results_dir, "mistral_dpo_prompts_and_responses.txt")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(dpo_results, f, ensure_ascii=False, indent=2)

    with open(txt_path, "w", encoding="utf-8") as f:
        for i, res in enumerate(dpo_results, start=1):
            f.write("=" * 80 + "\n")
            f.write(f"EXAMPLE {i} | ID: {res['conversation_id']} | Actual partner: {res['actual_partner']}\n")
            f.write("=" * 80 + "\n\n")
            f.write("PROMPT:\n" + res["prompt"] + "\n\n")
            f.write("GOLD RESPONSE:\n" + res["gold_response"] + "\n\n")
            f.write("GENERATED RESPONSE:\n" + res["generated_response"] + "\n\n\n")

    metrics_dir = os.path.join(REPO_ROOT, "results/classifiers")
    os.makedirs(metrics_dir, exist_ok=True)
    metrics_path = os.path.join(metrics_dir, "mistral_dpo_training_metrics.json")
    with open(metrics_path, "w") as f:
        json.dump({
            "n_train_pairs": out["n_train_pairs"],
            "n_val_pairs": out["n_val_pairs"],
            "log_history": out["log_history"],
        }, f, indent=2)

    print(f"Saved {len(dpo_results)} test results to {json_path}")
    print(f"Saved training metrics to {metrics_path}")
    print("Next: score with scripts/score_generations.py + scripts/final_report.py (see dpo.ipynb's final cells)")
