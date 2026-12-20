#!/usr/bin/env python3
"""5,000-trial random permutation control test against lang/lexicons/de.json.gz."""
import gzip, json, os, random, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

def norm(s):
    s = s.lower()
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", s)

def load_lexicon():
    path = os.path.join(REPO, "lang", "lexicons", "de.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as f:
        d = json.load(f)
    raw = []
    if isinstance(d, dict):
        for v in d.values():
            if isinstance(v, list) and len(v) > 500:
                raw = v
                break
            if isinstance(v, dict) and len(v) > 500:
                raw = list(v.keys())
                break
        if not raw:
            raw = list(d.keys())
    else:
        raw = d
    return set(norm(w) for w in raw if isinstance(w, str) and norm(w))

def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                key[parts[0].strip()] = parts[1].strip()
    return key

def load_words():
    words = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"^L\d+:\s*(.+)$", line)
            if not m:
                continue
            for grp in re.split(r"\s{2,}|\s*/\s*", m.group(1).strip()):
                toks = [t for t in grp.strip().split() if t]
                if toks:
                    words.append(toks)
    return words

def score_mapping(words, mapping, lex):
    hits = 0
    char_hits = 0
    for w in words:
        s = norm("".join(mapping.get(t, "") for t in w))
        if s in lex:
            hits += 1
            char_hits += len(s)
    return (hits, char_hits)

def main():
    lex = load_lexicon()
    key = load_key()
    words = load_words()
    keys_list = sorted(key.keys())
    vals_list = [key[k] for k in keys_list]

    obs = score_mapping(words, key, lex)
    rng = random.Random(43)
    exceed = 0
    best_rand = (0, 0)
    for _ in range(5000):
        perm = vals_list[:]
        rng.shuffle(perm)
        m = dict(zip(keys_list, perm))
        sc = score_mapping(words, m, lex)
        if sc > best_rand:
            best_rand = sc
        if sc >= obs:
            exceed += 1
    p_val = (exceed + 1) / (5000 + 1)
    verdict = "pass" if exceed == 0 else "fail"
    print(f"lexicon: de ({len(lex)} forms)")
    print(f"observed: words={obs[0]}/{len(words)}, chars={obs[1]}")
    print(f"random_best: words={best_rand[0]}/{len(words)}, chars={best_rand[1]}")
    print(f"exceedances: {exceed}/5000 (p = {p_val:.6f})")
    print(f"verdict: {verdict}")
    if verdict != "pass":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
