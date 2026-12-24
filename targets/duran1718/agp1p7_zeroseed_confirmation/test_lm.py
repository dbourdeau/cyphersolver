import os, re, math, random, time
import numpy as np
from collections import Counter, defaultdict

SCRATCH = r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\decode_179\target_355"
ALPH = "abcdefghijklmnopqrstuvwxyz"
C2I = {c: i for i, c in enumerate(ALPH)}

def normalize_es(text):
    # Normalize Spanish accents to base ASCII a-z, strip spaces/punct
    trans = str.maketrans(
        "áéíóúüñÁÉÍÓÚÜÑ",
        "aeiouunaeiouun"
    )
    text = text.translate(trans).lower()
    return re.sub(r"[^a-z]", "", text)

def build_lm():
    cache_path = os.path.join(SCRATCH, "es_quijote_4gram.npy")
    if os.path.exists(cache_path):
        return np.load(cache_path)
    with open(os.path.join(SCRATCH, "don_quijote.txt"), encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    # Strip Gutenberg header/footer
    s = raw.find("En un lugar de la Mancha")
    e = raw.find("End of the Project Gutenberg")
    if s != -1: raw = raw[s:e if e != -1 else len(raw)]
    clean = normalize_es(raw)
    print(f"Normalized Don Quijote corpus: {len(clean):,} chars")
    arr = np.fromiter((C2I[c] for c in clean), dtype=np.int32, count=len(clean))
    # 4-gram counts: 26^4 = 456,976
    idx4 = arr[:-3] * (26**3) + arr[1:-2] * (26**2) + arr[2:-1] * 26 + arr[3:]
    counts4 = np.bincount(idx4, minlength=26**4).astype(np.float64)
    # 3-gram counts for conditional P(c4 | c1 c2 c3)
    counts4_3d = counts4.reshape(26**3, 26)
    totals3 = counts4_3d.sum(axis=1, keepdims=True)
    # Add-0.1 smoothing
    probs = (counts4_3d + 0.05) / (totals3 + 0.05 * 26)
    logp = np.log(probs).reshape(26**4).astype(np.float32)
    np.save(cache_path, logp)
    return logp

def score_stream(s, logp):
    if len(s) < 4:
        return -10.0 * len(s)
    arr = [C2I[c] for c in s if c in C2I]
    n = len(arr)
    if n < 4:
        return -10.0 * n
    tot = 0.0
    for i in range(n - 3):
        idx = ((arr[i] * 26 + arr[i+1]) * 26 + arr[i+2]) * 26 + arr[i+3]
        tot += float(logp[idx])
    return tot / (n - 3)

def load_pages():
    pages = defaultdict(list)
    with open(os.path.join(SCRATCH, "orig_ciphertext.tsv"), encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"): continue
            parts = line.split("\t")
            if len(parts) < 4 or not parts[3].isdigit(): continue
            pages[parts[0]].append(int(parts[3]))
    return pages

def load_orig_key():
    key = {}
    with open(os.path.join(SCRATCH, "orig_key.tsv"), encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("code\t"): continue
            c, v, n, fl = line.split("\t")
            if v == "(empty)": key[int(c)] = ""
            else: key[int(c)] = normalize_es(v)
    return key

if __name__ == "__main__":
    logp = build_lm()
    pages = load_pages()
    key = load_orig_key()
    rng = random.Random(42)

    for pname in ["P4", "f2r", "f2v"]:
        toks = pages[pname]
        # Score contiguous decoded spans (split at unknown tokens)
        def eval_key(kmap):
            spans = []
            cur = []
            for t in toks:
                if t in kmap:
                    cur.append(kmap[t])
                else:
                    if cur:
                        spans.append("".join(cur))
                        cur = []
            if cur: spans.append("".join(cur))
            tot = 0.0
            cnt = 0
            for sp in spans:
                arr = [C2I[c] for c in sp if c in C2I]
                if len(arr) >= 4:
                    for i in range(len(arr) - 3):
                        idx = ((arr[i]*26 + arr[i+1])*26 + arr[i+2])*26 + arr[i+3]
                        tot += float(logp[idx])
                        cnt += 1
            return tot / cnt if cnt else -10.0, cnt

        real_score, real_cnt = eval_key(key)
        # 5000 random permutations of the key values present on this page
        used_codes = sorted(set(t for t in toks if t in key))
        vals = [key[c] for c in used_codes]
        null_scores = []
        beats = 0
        for _ in range(5000):
            perm = vals[:]
            rng.shuffle(perm)
            pmap = dict(zip(used_codes, perm))
            sc, _ = eval_key(pmap)
            null_scores.append(sc)
            if sc >= real_score:
                beats += 1
        mu = float(np.mean(null_scores))
        sd = float(np.std(null_scores))
        z = (real_score - mu) / sd if sd > 0 else 0.0
        print(f"Page {pname}: real={real_score:.4f} (n4={real_cnt}) vs null={mu:.4f}+/-{sd:.4f} -> z={z:+.2f}, beats={beats}/5000")
