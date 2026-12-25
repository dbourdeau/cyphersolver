"""5,000-trial random key permutation control for targets/duran1718 using repo lang/lexicons/es.json.gz.

Reads ../ciphertext.tsv and ../key_ciphertext_only.tsv (or ../key.tsv) via relative
paths from __file__ and builds a generic Spanish character 4-gram LM directly from
../../../lang/lexicons/es.json.gz with zero external/local dependencies.
"""
import gzip
import json
import random
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
REPO_ROOT = TARGET_DIR.parent.parent
ES_LEXICON = REPO_ROOT / "lang" / "lexicons" / "es.json.gz"

ALPH = "abcdefghijklmnopqrstuvwxyz"
C2I = {c: i for i, c in enumerate(ALPH)}


def normalize_es(text):
    trans = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunaeiouun")
    return re.sub(r"[^a-z]", "", text.translate(trans).lower())


def build_lm(lexicon_path=ES_LEXICON):
    with gzip.open(lexicon_path, "rt", encoding="utf-8") as fh:
        lex = json.load(fh)
    c4 = np.zeros(26**4, dtype=np.float64)
    c3 = np.zeros(26**3, dtype=np.float64)
    c2 = np.zeros(26**2, dtype=np.float64)
    c1 = np.zeros(26, dtype=np.float64)
    for w, cnt in lex.items():
        wn = normalize_es(w)
        if not wn:
            continue
        arr = [C2I[c] for c in wn]
        for a in arr:
            c1[a] += cnt
        for i in range(len(arr) - 1):
            c2[arr[i] * 26 + arr[i + 1]] += cnt
        for i in range(len(arr) - 2):
            c3[(arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]] += cnt
        for i in range(len(arr) - 3):
            c4[((arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]) * 26 + arr[i + 3]] += cnt
    p1 = (c1 + 1.0) / (c1.sum() + 26.0)
    p2 = (c2.reshape(26, 26) + 0.5 * p1[None, :]) / (c2.reshape(26, 26).sum(axis=1, keepdims=True) + 0.5)
    p3 = (c3.reshape(26**2, 26) + 0.5 * np.tile(p2, (26, 1))) / (c3.reshape(26**2, 26).sum(axis=1, keepdims=True) + 0.5)
    p4 = (c4.reshape(26**3, 26) + 0.5 * np.tile(p3, (26, 1))) / (c4.reshape(26**3, 26).sum(axis=1, keepdims=True) + 0.5)
    return np.log(p4).reshape(26**4).astype(np.float32)


def find_key_path(target_dir=TARGET_DIR):
    for name in ("key_ciphertext_only.tsv", "key.tsv"):
        p = target_dir / name
        if p.exists():
            return p
    raise FileNotFoundError(f"Neither key_ciphertext_only.tsv nor key.tsv found in {target_dir}")


def load_pages(target_dir=TARGET_DIR):
    pages = defaultdict(list)
    with open(target_dir / "ciphertext.tsv", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("folio\t"):
                continue
            parts = line.split("\t")
            if len(parts) < 4 or not parts[3].isdigit():
                continue
            pages[parts[0]].append(int(parts[3]))
    return pages


def load_orig_key(target_dir=TARGET_DIR):
    key = {}
    with open(find_key_path(target_dir), encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            c, v, _n, _fl = line.split("\t")
            key[int(c)] = "" if v == "(empty)" else normalize_es(v)
    return key


def eval_key(toks, kmap, logp):
    spans, cur = [], []
    for t in toks:
        if t in kmap:
            cur.append(kmap[t])
        else:
            if cur:
                spans.append("".join(cur))
                cur = []
    if cur:
        spans.append("".join(cur))
    tot = 0.0
    cnt = 0
    for sp in spans:
        arr = [C2I[c] for c in sp if c in C2I]
        if len(arr) >= 4:
            for i in range(len(arr) - 3):
                idx = ((arr[i] * 26 + arr[i + 1]) * 26 + arr[i + 2]) * 26 + arr[i + 3]
                tot += float(logp[idx])
                cnt += 1
    return (tot / cnt if cnt else -10.0), cnt


def main():
    logp = build_lm()
    pages = load_pages()
    key = load_orig_key()
    rng = random.Random(42)

    for pname in ["P4", "f2r", "f2v"]:
        toks = pages[pname]
        real_score, real_cnt = eval_key(toks, key, logp)
        used_codes = sorted(set(t for t in toks if t in key))
        vals = [key[c] for c in used_codes]
        null_scores = []
        beats = 0
        for _ in range(5000):
            perm = vals[:]
            rng.shuffle(perm)
            pmap = dict(zip(used_codes, perm))
            sc, _ = eval_key(toks, pmap, logp)
            null_scores.append(sc)
            if sc >= real_score:
                beats += 1
        mu = float(np.mean(null_scores))
        sd = float(np.std(null_scores))
        z = (real_score - mu) / sd if sd > 0 else 0.0
        print(f"Page {pname}: real={real_score:.4f} (n4={real_cnt}) vs null={mu:.4f}+/-{sd:.4f} -> z={z:+.2f}, beats={beats}/5000")


if __name__ == "__main__":
    main()
