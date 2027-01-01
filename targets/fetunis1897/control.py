#!/usr/bin/env python3
"""Statistical controls (Ctrl 1 random keys + Ctrl 2 matched synthetic SA) on frozen repo French LMs."""
import json, math, random, re
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
CACHE = REPO / "lang" / "cache"
A25 = "abcdefghijklmnopqrstuvxyz"

def load_lm(name):
    meta = json.loads((CACHE / f"{name}.json").read_text(encoding="utf-8"))
    arr = np.load(CACHE / f"{name}.npy").astype(np.float32).ravel()
    alpha = meta["alpha"]
    am = {c: i for i, c in enumerate(alpha)}
    return arr, alpha, am, meta["order"]

def score_text(text, arr, am, V, order):
    idx = [am[c] for c in text if c in am]
    if len(idx) < order:
        return -20.0
    s = 0.0
    for i in range(len(idx) - order + 1):
        k = 0
        for j in range(order):
            k = k * V + idx[i + j]
        s += float(arr[k])
    return s / (len(idx) - order + 1)

def main():
    c2p = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["key"]
    lines = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"): continue
        _, txt = line.split("\t", 1)
        clean = re.sub(r"\{[^}]*\}", " ", txt)
        clean = re.sub(r"[^a-zA-Z]+", " ", clean).strip().lower()
        lines.append(clean)
    ct_sp = " ".join(lines)
    ct_ns = ct_sp.replace(" ", "")
    pt_sp = "".join(c2p.get(c, c) for c in ct_sp)
    pt_ns = pt_sp.replace(" ", "")

    arr4, al4, am4, o4 = load_lm("fr-modern.o4.ns")
    arr5, al5, am5, o5 = load_lm("fr-modern.o5.sp")
    V4, V5 = len(al4), len(al5)

    real4 = score_text(pt_ns, arr4, am4, V4, o4)
    real5 = score_text(" " + pt_sp + " ", arr5, am5, V5, o5)
    print(f"Real scores: o4.ns={real4:.4f}, o5.sp={real5:.4f} (letters={len(ct_ns)})")

    rng = random.Random(20270101)
    # Ctrl 1: 2000 random 25-letter bijections
    s4s, s5s = [], []
    b4 = b5 = 0
    letters = list(A25)
    for _ in range(2000):
        perm = letters[:]
        rng.shuffle(perm)
        mp = dict(zip(letters, perm))
        d_sp = "".join(mp.get(c, c) for c in ct_sp)
        s4 = score_text(d_sp.replace(" ", ""), arr4, am4, V4, o4)
        s5 = score_text(" " + d_sp + " ", arr5, am5, V5, o5)
        s4s.append(s4); s5s.append(s5)
        if s4 >= real4: b4 += 1
        if s5 >= real5: b5 += 1
    m4, sd4 = float(np.mean(s4s)), float(np.std(s4s))
    m5, sd5 = float(np.mean(s5s)), float(np.std(s5s))
    z4 = (real4 - m4) / sd4
    z5 = (real5 - m5) / sd5
    print(f"Ctrl 1 (2000 random keys): o4.ns mean={m4:.4f}+/-{sd4:.4f} z={z4:+.2f} beats={b4}/2000")
    print(f"Ctrl 1 (2000 random keys): o5.sp mean={m5:.4f}+/-{sd5:.4f} z={z5:+.2f} beats={b5}/2000")

    # Ctrl 2: 25 matched synthetic gibberish ciphertexts solved by SA on o5.sp
    words_lens = [len(w) for w in ct_sp.split()]
    pool = list(ct_ns)
    sa_scores = []
    b_sa = 0
    sp_idx = am5[" "]
    V5_2, V5_3, V5_4 = V5*V5, V5*V5*V5, V5*V5*V5*V5

    def sa_solve(syn_sp, seed):
        r = random.Random(seed)
        # Encode syn_sp as integer symbols (0..24 for a25, 25 for space)
        a2i = {c: i for i, c in enumerate(A25)}
        seq = [25] + [a2i[c] if c in a2i else 25 for c in syn_sp] + [25]
        # Map 0..24 -> index in am5, 25 -> sp_idx
        p_idx = [am5[c] for c in A25]
        cur = p_idx[:]
        r.shuffle(cur)
        def eval_map(mp_arr):
            s = 0.0
            n = len(seq) - 4
            for i in range(n):
                c0 = sp_idx if seq[i] == 25 else mp_arr[seq[i]]
                c1 = sp_idx if seq[i+1] == 25 else mp_arr[seq[i+1]]
                c2 = sp_idx if seq[i+2] == 25 else mp_arr[seq[i+2]]
                c3 = sp_idx if seq[i+3] == 25 else mp_arr[seq[i+3]]
                c4 = sp_idx if seq[i+4] == 25 else mp_arr[seq[i+4]]
                s += float(arr5[c0*V5_4 + c1*V5_3 + c2*V5_2 + c3*V5 + c4])
            return s / n
        cur_s = eval_map(cur)
        best_s = cur_s
        steps = 4000
        for step in range(steps):
            t = 1.5 * (0.02 ** (step / steps))
            i, j = r.sample(range(25), 2)
            cur[i], cur[j] = cur[j], cur[i]
            ns = eval_map(cur)
            if ns > cur_s or r.random() < math.exp((ns - cur_s) / t):
                cur_s = ns
                if ns > best_s: best_s = ns
            else:
                cur[i], cur[j] = cur[j], cur[i]
        return best_s

    for trial in range(25):
        p = pool[:]
        rng.shuffle(p)
        pos = 0
        ws = []
        for wl in words_lens:
            ws.append("".join(p[pos:pos+wl]))
            pos += wl
        syn = " ".join(ws)
        sc = sa_solve(syn, 1000 + trial)
        sa_scores.append(sc)
        if sc >= real5: b_sa += 1
    ms, sds = float(np.mean(sa_scores)), float(np.std(sa_scores))
    zs = (real5 - ms) / sds
    print(f"Ctrl 2 (25 matched SA on o5.sp): mean={ms:.4f}+/-{sds:.4f} max={max(sa_scores):.4f} z={zs:+.2f} beats={b_sa}/25")

if __name__ == "__main__":
    main()
