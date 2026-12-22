"""Null-key Monte Carlo control for escontria1902 (Spanish character-trigram log-likelihood)."""
import gzip, json, math, pathlib, random, re, statistics, unicodedata
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent

def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn" and "a" <= c <= "z")

def load_trigram_model():
    lex_path = REPO / "lang" / "lexicons" / "es.json.gz"
    counts = Counter()
    with gzip.open(lex_path, "rt", encoding="utf-8") as f:
        data = json.load(f)
    words = data.keys() if isinstance(data, dict) else data
    for w in words:
        nw = norm(w)
        if len(nw) >= 3:
            for i in range(len(nw) - 2):
                counts[nw[i:i+3]] += 1
    total = sum(counts.values()) + 26**3
    return counts, total

def score_text(text, counts, total):
    s = norm(text)
    if len(s) < 3:
        return 0.0
    return sum(math.log((counts.get(s[i:i+3], 0) + 1) / total) for i in range(len(s) - 2)) / (len(s) - 2)

def main():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        next(f)
        for line in f:
            line = line.rstrip("\n")
            if not line: continue
            code, val, *_ = line.split("\t")
            key[code] = val

    toks = []
    with open(HERE / "transcription.txt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"): continue
            _, rest = line.split(": ", 1)
            for m in re.finditer(r"\{([^}]+)\}|(\S+)", rest):
                if m.group(2) is not None:
                    toks.append(m.group(2))

    counts, total = load_trigram_model()
    real_text = "".join(key[t] for t in toks if t in key)
    real_score = score_text(real_text, counts, total)

    codes = list(key.keys())
    vals = list(key.values())
    rng = random.Random(19020128)
    null_scores = []
    trials = 1000
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        nk = dict(zip(codes, perm))
        nt = "".join(nk[t] for t in toks if t in nk)
        null_scores.append(score_text(nt, counts, total))

    mean = statistics.mean(null_scores)
    stdev = statistics.stdev(null_scores)
    z = (real_score - mean) / stdev if stdev > 0 else 0.0
    exceed = sum(1 for s in null_scores if s >= real_score)
    p = (exceed + 1) / (trials + 1)

    out = (
        f"escontria1902 null-key Monte Carlo control ({trials} permutations, Spanish lexicon trigrams)\n"
        f"real_score = {real_score:.4f}\n"
        f"null_mean  = {mean:.4f}\n"
        f"null_sd    = {stdev:.4f}\n"
        f"z_score    = {z:.2f}\n"
        f"exceeded   = {exceed}/{trials} (p < {p:.4f})\n"
    )
    (HERE / "control_out.txt").write_text(out, encoding="utf-8")
    print(out, end="")

if __name__ == "__main__":
    main()
