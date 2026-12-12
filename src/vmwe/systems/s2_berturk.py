"""S2: BERTurk token classification (torch and transformers are imported only when needed).

Tags are B-/I-<category> and O. An I tag joins the latest MWE of its category even across O tags,
so discontinuous expressions can be represented. A token shared by two MWEs keeps the first one.
Each word is classified from its first subword.
"""

from __future__ import annotations

import random
import time

from ..cupt import MWE, Sentence

MODEL_NAME = "dbmdz/bert-base-turkish-cased"
CATEGORIES = ("VID", "LVC.full")
TAGS = ["O"] + [f"{p}-{c}" for c in CATEGORIES for p in ("B", "I")]
TAG_ID = {t: i for i, t in enumerate(TAGS)}


def encode_tags(n_tokens: int, mwes: list[MWE]) -> list[str]:
    tags = ["O"] * n_tokens
    for m in mwes:
        if m.category not in CATEGORIES or any(tags[i - 1] != "O" for i in m.token_ids):
            continue
        for j, i in enumerate(m.token_ids):
            tags[i - 1] = f"{'I' if j else 'B'}-{m.category}"
    return tags


def decode_tags(tags: list[str]) -> list[MWE]:
    open_mwe: dict[str, list[int]] = {}
    groups: list[tuple[str, list[int]]] = []
    for i, tag in enumerate(tags, start=1):
        if tag == "O":
            continue
        prefix, category = tag.split("-", 1)
        if prefix == "B" or category not in open_mwe:
            open_mwe[category] = []
            groups.append((category, open_mwe[category]))
        open_mwe[category].append(i)
    return [MWE(c, tuple(ids)) for c, ids in groups if len(ids) > 1]


def _batches(sentences: list[Sentence], tokenizer, order: list[int], batch_size: int,
             max_len: int, with_labels: bool):
    for start in range(0, len(order), batch_size):
        index = order[start:start + batch_size]
        words = [[t.form for t in sentences[i].tokens] for i in index]
        enc = tokenizer(words, is_split_into_words=True, truncation=True, max_length=max_len,
                        padding=True, return_tensors="pt")
        firsts = []  # per sentence: (subword position, word index) of each first subword
        for row in range(len(index)):
            previous, first = None, []
            for pos, word in enumerate(enc.word_ids(row)):
                if word is not None and word != previous:
                    first.append((pos, word))
                previous = word
            firsts.append(first)
        labels = None
        if with_labels:
            import torch

            labels = torch.full(enc["input_ids"].shape, -100, dtype=torch.long)
            for row, i in enumerate(index):
                tags = encode_tags(len(sentences[i].tokens), sentences[i].gold_mwes())
                for pos, word in firsts[row]:
                    labels[row, pos] = TAG_ID[tags[word]]
        yield index, enc, firsts, labels


def token_probs(model, tokenizer, sentences: list[Sentence], device: str, batch_size: int = 32):
    """Per sentence, an (n_tokens, len(TAGS)) float32 array of tag probabilities.

    Words cut off by the 512-subword limit get probability 1 for O.
    """
    import numpy as np
    import torch

    model.eval()
    out = []
    for sent in sentences:
        probs = np.zeros((len(sent.tokens), len(TAGS)), dtype=np.float32)
        probs[:, TAG_ID["O"]] = 1.0
        out.append(probs)
    order = list(range(len(sentences)))
    with torch.no_grad():
        for index, enc, firsts, _ in _batches(sentences, tokenizer, order, batch_size, 512, False):
            soft = model(**enc.to(device)).logits.float().softmax(-1).cpu().numpy()
            for row, i in enumerate(index):
                for pos, word in firsts[row]:
                    out[i][word] = soft[row, pos]
    return out


def decode_probs(probs) -> list[MWE]:
    """MWEs of the most probable tag sequence."""
    return decode_tags([TAGS[int(j)] for j in probs.argmax(-1)])


def predict(model, tokenizer, sentences: list[Sentence], device: str, batch_size: int = 32) -> list[list[MWE]]:
    return [decode_probs(p) for p in token_probs(model, tokenizer, sentences, device, batch_size)]


def train_model(sentences: list[Sentence], epochs: int, seed: int, batch_size: int = 16,
                max_len: int = 128, lr: float = 3e-5, on_epoch=None):
    """Fine-tune BERTurk; `on_epoch(epoch, model, tokenizer, device)` runs after every epoch."""
    import torch
    from transformers import (AutoModelForTokenClassification, AutoTokenizer,
                              get_linear_schedule_with_warmup)

    random.seed(seed)
    torch.manual_seed(seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForTokenClassification.from_pretrained(
        MODEL_NAME, num_labels=len(TAGS), id2label=dict(enumerate(TAGS)), label2id=TAG_ID).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    steps = epochs * ((len(sentences) + batch_size - 1) // batch_size)
    scheduler = get_linear_schedule_with_warmup(optimizer, steps // 10, steps)
    use_amp = device == "cuda"
    scaler = torch.amp.GradScaler(device, enabled=use_amp)
    for epoch in range(1, epochs + 1):
        model.train()
        order = list(range(len(sentences)))
        random.shuffle(order)
        total = n = 0
        started = time.time()
        for _, enc, _, labels in _batches(sentences, tokenizer, order, batch_size, max_len, True):
            with torch.autocast(device, dtype=torch.float16, enabled=use_amp):
                loss = model(**enc.to(device), labels=labels.to(device)).loss
            optimizer.zero_grad()
            scaler.scale(loss).backward()
            scaler.unscale_(optimizer)
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            scale = scaler.get_scale()
            scaler.step(optimizer)
            scaler.update()
            if scaler.get_scale() >= scale:  # the optimizer step was not skipped
                scheduler.step()
            total += float(loss.detach())
            n += 1
        print(f"epoch {epoch}/{epochs}: mean loss {total / max(n, 1):.4f}, "
              f"{time.time() - started:.0f}s", flush=True)
        if on_epoch:
            on_epoch(epoch, model, tokenizer, device)
    return model, tokenizer, device
