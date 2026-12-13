"""Remote CUDA only. A single fit on the public training bank, no evaluation inputs."""
import hashlib
import json
import math
import os
from pathlib import Path
import random
import sys
import time

from verify import HERE, LABELS, MANIFEST, compare, data, load_predictions, require

SEED = 1298851
EPOCHS = 8
BATCH = 8
BASE_LR = 2.0e-4
OUT = HERE / "out"
MODEL = HERE / "model"
REV = "5a06298f374dae1fb918d73fba72c7722ce71d36"


def emit(name, obj):
    with (OUT / name).open("x") as f:
        json.dump(obj, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")
    print(name, flush=True)


def hash_file(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main():
    require(sys.platform == "linux" and os.getenv("QAB_APPROVED_REMOTE") == "one-fit",
            "requires the credited remote VM")
    os.environ.update(HF_HUB_OFFLINE="1", TOKENIZERS_PARALLELISM="false")
    import torch
    from torch.nn.functional import cross_entropy
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from peft import LoraConfig, get_peft_model

    require(torch.cuda.is_available() and torch.cuda.device_count() == 1, "one CUDA GPU")
    gpu = torch.cuda.get_device_properties(0)
    require(gpu.total_memory >= 38 * 2**30 and "4090" not in gpu.name, "wrong accelerator")
    require(torch.cuda.is_bf16_supported(), "BF16 required")
    rows = data()
    require(len(rows) % BATCH == 0, "incomplete batch")
    OUT.mkdir(exist_ok=False)
    torch.manual_seed(SEED)
    rng = random.Random(SEED)
    tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True, trust_remote_code=False)
    enc = lambda s: tok.encode(s, add_special_tokens=False)
    prompts = [[tok.bos_token_id] + enc(r["prompt"]) for r in rows]
    choices = []
    plans = []
    for row, ids in zip(rows, prompts):
        completions = [enc(row["prompt"] + " " + letter) for letter in LABELS]
        require(all(seq[:-1] == ids[1:] for seq in completions), "choice boundary")
        letters = [seq[-1] for seq in completions]
        require(len(set(letters)) == 3 and (not choices or choices == letters), "choice IDs")
        choices = letters
        text = row["prompt"] + " " + row["answer"] + "\n" + row["work"]
        sequence = [tok.bos_token_id] + enc(text) + [tok.eos_token_id]
        require(sequence[:len(ids) + 1] == ids + [letters[LABELS.index(row["answer"])]],
                "teacher forcing boundary")
        plans.append(sequence)
    require(max(map(len, plans)) <= 320, "input budget")
    policy = AutoModelForCausalLM.from_pretrained(
        MODEL, torch_dtype=torch.bfloat16, local_files_only=True, trust_remote_code=False,
        device_map={"": 0}, attn_implementation="sdpa")
    policy.config.use_cache = False
    count = sum(p.numel() for p in policy.parameters())
    require(count == 10731524096 and policy.config.num_hidden_layers == 48, "wrong model")
    all_ids = list(range(len(rows)))
    steps = EPOCHS * len(rows) // BATCH
    emit("config.json", dict(seed=SEED, epochs=EPOCHS, steps=steps, batch=BATCH, lr=BASE_LR,
                             choices=choices, revision=REV, data=MANIFEST, parameters=count,
                             device=gpu.name, vram=gpu.total_memory, torch=torch.__version__,
                             max_len=max(map(len, plans)), training_tokens=sum(map(len, plans))))
    choice_ids = torch.tensor(choices, device="cuda")
    labels = torch.tensor([LABELS.index(r["answer"]) for r in rows], device="cuda")
    lengths = [len(p) for p in prompts]
    positions = torch.tensor([n - 1 for n in lengths], device="cuda")
    batch_index = torch.arange(BATCH, device="cuda")

    def make_batch(index, training):
        sequences = plans if training else prompts
        width = max(len(sequences[i]) for i in index)
        array = [sequences[i] + [tok.eos_token_id] * (width - len(sequences[i])) for i in index]
        return torch.tensor(array, dtype=torch.long, device="cuda")

    # Right padding is causally invisible at every position used below.
    def score(index):
        inputs = make_batch(index, False)
        hidden = policy.model(input_ids=inputs, use_cache=False).last_hidden_state
        return policy.lm_head(hidden[batch_index, positions[index]]).index_select(1, choice_ids).float()

    @torch.no_grad()
    def predict(phase):
        policy.eval()
        start = time.monotonic()
        values = torch.cat([score(all_ids[i:i+BATCH]) for i in range(0, len(rows), BATCH)])
        require(torch.isfinite(values).all().item(), "nonfinite predictions")
        path = OUT / (phase + ".jsonl")
        with path.open("x") as f:
            for item, logits in zip(rows, values.tolist()):
                pred = dict(id=item["id"], prompt_sha256=hashlib.sha256(item["prompt"].encode()).hexdigest(),
                            logits=logits, answer=LABELS[logits.index(max(logits))])
                f.write(json.dumps(pred, sort_keys=True, allow_nan=False) + "\n")
        predictions = load_predictions(path, rows)
        emit(phase + ".json", dict(seconds=time.monotonic()-start, predictions_sha256=hash_file(path),
                                  count=len(predictions)))
        return predictions, values

    baseline, bare = predict("before")
    tuning = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, bias="none",
                        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
                        layers_to_transform=list(range(32, 48)), task_type="CAUSAL_LM")
    adapter = get_peft_model(policy, tuning)
    # PEFT injects the new projections into the same original module.
    require(adapter.get_base_model() is policy, "unbound adapter")
    params = [p for p in policy.parameters() if p.requires_grad]
    require(len(params) == 16 * 4 * 2 and all(p.dtype == torch.float32 for p in params),
            "invalid trainable parameter set")
    optimizer = torch.optim.AdamW(params, lr=BASE_LR, weight_decay=0.01)
    with torch.no_grad():
        adapter.eval()
        zero = torch.cat([score(all_ids[i:i+BATCH]) for i in range(0, len(rows), BATCH)])
        require(torch.equal(bare, zero), "adapter changes baseline before training")
    emit("zero-check.json", dict(equal_logits=True, count=len(rows),
                                 trainable=sum(p.numel() for p in params)))

    def objective(index):
        x = make_batch(index, True)
        h = policy.model(input_ids=x, use_cache=False).last_hidden_state
        z = policy.lm_head(h[batch_index, positions[index]]).index_select(1, choice_ids).float()
        decision = cross_entropy(z, labels[index])
        # Supervise only the worked calculation after the answer, never prompt padding.
        work_hidden, work_target = [], []
        for j, i in enumerate(index):
            start, end = lengths[i], len(plans[i]) - 1
            work_hidden.append(h[j, start:end])
            work_target.append(x[j, start+1:end+1])
        explanation = cross_entropy(policy.lm_head(torch.cat(work_hidden)).float(), torch.cat(work_target))
        return decision + 0.25 * explanation

    adapter.train()
    control = all_ids[:BATCH]
    test_loss = objective(control)
    test_loss.backward()
    norm = torch.nn.utils.clip_grad_norm_(params, 1.0, error_if_nonfinite=True).item()
    require(norm > 0 and len(optimizer.state) == 0, "no gradient or optimizer already changed")
    optimizer.zero_grad(set_to_none=True)
    emit("preflight.json", dict(gradient_norm=norm, optimizer_steps=0, loss=test_loss.item(),
                                peak_bytes=torch.cuda.max_memory_allocated()))
    # The owner checks the completed dry forward/backward and approves this VM once.
    limit = time.monotonic() + 900
    while not (HERE / "allow-one-fit").exists():
        require(time.monotonic() < limit, "no launch marker")
        time.sleep(2)
    require((HERE / "allow-one-fit").read_text().strip() == MANIFEST, "wrong fit binding")
    emit("fit-started.json", dict(steps=steps, train_sha256=MANIFEST, unix=time.time()))
    start, step = time.monotonic(), 0
    with (OUT / "loss.jsonl").open("x", buffering=1) as log:
        for epoch in range(EPOCHS):
            order = all_ids.copy()
            rng.shuffle(order)
            for k in range(0, len(order), BATCH):
                step += 1
                warm = 12
                progress = max(0, (step - warm) / (steps - warm))
                lr = BASE_LR * min(1.0, step/warm) * (0.55 + 0.45 * math.cos(math.pi * progress))
                optimizer.param_groups[0]["lr"] = lr
                optimizer.zero_grad(set_to_none=True)
                loss = objective(order[k:k+BATCH])
                loss.backward()
                norm = torch.nn.utils.clip_grad_norm_(params, 1.0, error_if_nonfinite=True).item()
                require(math.isfinite(loss.item()), "nonfinite loss")
                optimizer.step()
                log.write(json.dumps(dict(epoch=epoch+1, step=step, lr=lr, norm=norm,
                                          loss=loss.item(), seconds=time.monotonic()-start))+"\n")
                if step % 12 == 0:
                    print("finished step", step, "elapsed", round(time.monotonic()-start, 2), flush=True)
    require(step == steps, "incomplete fit")
    adapter.save_pretrained(OUT / "adapter", safe_serialization=True)
    emit("trained.json", dict(steps=step, seconds=time.monotonic()-start,
                              peak_bytes=torch.cuda.max_memory_allocated(),
                              weights=hash_file(OUT / "adapter" / "adapter_model.safetensors")))
    tuned, _ = predict("after")
    emit("scores.json", compare(rows, baseline, tuned))


if __name__ == "__main__":
    main()
