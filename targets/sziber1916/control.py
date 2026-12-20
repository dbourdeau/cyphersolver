#!/usr/bin/env python3
"""5,000-trial random permutation control for sziber1916 (catalogue 7188) against lang/lexicons/hu.json.gz."""
import gzip, json, math, os, random, re, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

def fold(s):
    return s.lower().replace("j", "i").replace("v", "u").replace("y", "i")

def load_hu_models():
    path = os.path.join(REPO, "lang", "lexicons", "hu.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as f:
        raw = json.load(f)
    lex = {w for w, c in raw.items() if len(w) >= 2 and c >= 2}
    # Build character trigram log-probabilities directly from hu.json.gz
    tri = {}
    tot = 0
    for w, c in raw.items():
        if not w.isalpha():
            continue
        pw = f"^{w}$"
        for i in range(len(pw) - 2):
            g = pw[i:i+3]
            tri[g] = tri.get(g, 0) + c
            tot += c
    return lex, tri, tot

def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                c, v = line.split("\t", 1)
                key[c.strip()] = fold(v.strip())
    return key

def load_words():
    words = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("L") and ":" in line:
                body = line.split(":", 1)[1].strip()
                for grp in re.split(r"\s{2,}", body):
                    toks = [t for t in grp.strip().split() if t]
                    if toks:
                        words.append(toks)
    return words

def score_mapping(words, m, lex, tri, tot):
    # Combined word-substring coverage (pure hu.json.gz) + trigram log-likelihood
    ll = 0.0
    cov = 0
    for w in words:
        s = "".join(m[t] for t in w)
        # longest lexicon match inside word (handles Hungarian possessive/proper suffixes like kedves+ed)
        best = 0
        for i in range(len(s)):
            for j in range(i + 2, len(s) + 1):
                if s[i:j] in lex and (j - i) > best:
                    best = j - i
        cov += best
        pw = f"^{s}$"
        for i in range(len(pw) - 2):
            ll += math.log((tri.get(pw[i:i+3], 0) + 0.5) / (tot + 0.5 * 20000))
    return cov * 4.0 + ll

def main():
    lex, tri, tot = load_hu_models()
    key = load_key()
    words = load_words()
    types = sorted(key.keys())
    vals = [key[t] for t in types]

    obs = score_mapping(words, key, lex, tri, tot)
    rng = random.Random(7188)
    trials = 5000
    nulls = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score_mapping(words, dict(zip(types, perm)), lex, tri, tot)
        nulls.append(sc)
        if sc >= obs:
            exceed += 1
    mean = statistics.mean(nulls)
    sd = statistics.pstdev(nulls) or 1e-9
    z = (obs - mean) / sd
    p_val = (exceed + 1) / (trials + 1)
    verdict = "pass" if exceed == 0 else "fail"
    print(f"lexicon: hu ({len(lex)} forms, pure hu.json.gz)")
    print(f"observed_score: {obs:.2f} (null_mean={mean:.2f}, null_sd={sd:.2f}, null_max={max(nulls):.2f}, z={z:.2f})")
    print(f"exceedances: {exceed}/{trials} (p = {p_val:.6f})")
    print(f"verdict: {verdict}")
    if verdict != "pass":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
