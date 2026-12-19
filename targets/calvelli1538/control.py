#!/usr/bin/env python3
"""5,000-trial Monte Carlo shuffled-key statistical control for calvelli1538 (Catalogue 2336)."""
import gzip
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
TRIALS = 5000
SEED = 20261219


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        key[parts[0]] = parts[1]
    return key


def load_tokens(path: Path) -> list[str]:
    toks: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        _, body = line.split("\t", 1)
        toks.extend(body.split())
    return toks


def load_it_bigrams(lex_path: Path) -> dict[str, float]:
    words = json.load(gzip.open(lex_path, "rt", encoding="utf-8"))
    counts: dict[str, float] = {}
    for w, f in words.items():
        s = w.lower().replace("v", "u").replace("j", "i")
        if not s.isalpha():
            continue
        wf = float(f)
        for i in range(len(s) - 1):
            bg = s[i : i + 2]
            counts[bg] = counts.get(bg, 0.0) + wf
    total = sum(counts.values())
    return {k: math.log(v / total) for k, v in counts.items()}


def load_it_words(lex_path: Path) -> set[str]:
    words = json.load(gzip.open(lex_path, "rt", encoding="utf-8"))
    return {
        w.lower().replace("v", "u").replace("j", "i")
        for w, f in words.items()
        if len(w) >= 3 and f >= 100 and w.isalpha()
    }


def score(text: str, bg: dict[str, float], floor: float, vocab: set[str]) -> float:
    # Bigram log-prob + bonus for attested Italian words >= 4 chars (contiguous scan)
    s = 0.0
    n = 0
    for i in range(len(text) - 1):
        a, b = text[i], text[i + 1]
        if a == "?" or b == "?":
            continue
        s += bg.get(a + b, floor)
        n += 1
    avg_bg = s / max(1, n)
    # Count distinct matched lexicon words (len >= 4) inside contiguous runs
    hits = 0
    for ln in range(4, 10):
        for i in range(len(text) - ln + 1):
            sub = text[i : i + ln]
            if "?" not in sub and sub in vocab:
                hits += 1
    return avg_bg + 0.08 * hits


def main() -> None:
    lex_path = REPO / "lang" / "lexicons" / "it.json.gz"
    bg = load_it_bigrams(lex_path)
    floor = min(bg.values()) - 2.0
    vocab = load_it_words(lex_path)
    key = load_key(HERE / "key.tsv")
    toks = load_tokens(HERE / "transcription.txt")

    mapped_codes = [c for c, v in key.items() if v != "?"]
    mapped_vals = [key[c] for c in mapped_codes]

    real_text = "".join(key[t] for t in toks)
    real_score = score(real_text, bg, floor, vocab)

    rng = random.Random(SEED)
    exceedances = 0
    rand_scores = []
    for _ in range(TRIALS):
        shuffled = mapped_vals[:]
        rng.shuffle(shuffled)
        k_rand = {c: "?" for c in key}
        for c, v in zip(mapped_codes, shuffled):
            k_rand[c] = v
        txt = "".join(k_rand[t] for t in toks)
        sc = score(txt, bg, floor, vocab)
        rand_scores.append(sc)
        if sc >= real_score:
            exceedances += 1

    mean_r = sum(rand_scores) / len(rand_scores)
    var_r = sum((x - mean_r) ** 2 for x in rand_scores) / len(rand_scores)
    std_r = math.sqrt(var_r) if var_r > 0 else 1.0
    z = (real_score - mean_r) / std_r
    verdict = "pass" if exceedances == 0 else "fail"

    result = {
        "target": "calvelli1538",
        "catalogue_id": 2336,
        "trials": TRIALS,
        "seed": SEED,
        "real_score": round(real_score, 4),
        "null_mean": round(mean_r, 4),
        "null_std": round(std_r, 4),
        "z_score": round(z, 2),
        "exceedances": exceedances,
        "p_value": round((exceedances + 1) / (TRIALS + 1), 6),
        "verdict": verdict,
    }
    print(json.dumps(result, indent=2))
    if verdict != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
