# -*- coding: utf-8 -*-
"""Blind search of Latin liturgy (Office and Mass) for the source of the Alphen text.
Usage: python liturgy_search.py <divinum-officium checkout>    (rapidfuzz, numpy)

Same score as vulgate_search.py: every word start opens a window of 40 or 72 letters; the blade's best window is ranked
against the best windows of 99 shuffles. Repeated windows (the Office repeats itself) are counted once.
"""
import glob, random, re, sys
import numpy as np
from rapidfuzz.process import cdist
from rapidfuzz.distance import LCSseq
from psalm_test import TEXTS, norm, words

KEEP = ["alphen_reread", "alphen_2014", "alphen_face_A", "alphen_face_B", "pos_paczkow", "pos_seewen",
        "pos_levetzow", "pos_liuksiala", "neg_fyris74", "neg_stomer"]
W, ref = [], []
files = sorted(glob.glob(sys.argv[1] + "/web/www/*/Latin/**/*.txt", recursive=True))
for f in files:
    if "Martyrologium" in f or "Regula" in f:
        continue
    for line in open(f, encoding="utf8", errors="ignore"):
        line = line.strip()
        # section heads, cross-references, rubrics, variables, citations
        if not line or line[0] in "[@!#$&(" or line.startswith("_"):
            continue
        line = re.sub(r"^(Ant|V|R|v|r|O|S|M|D|C|J)\.(br\.)?\s*", "", line)
        line = re.sub(r"\([^)]*\)|\{[^}]*\}|/:.*?:/|;;.*$|^\d+:\d+\w*", " ", line)
        ws = words(line)
        W += ws
        ref += [f.replace("\\", "/").split("/www/")[1]] * len(ws)
print("files", len(files), "words", len(W))
W = np.array(W, dtype=object)
s = "".join(W)
st = np.concatenate([[0], np.cumsum([len(x) for x in W])[:-1]])
psalm = "docetmanusmeas"
for L in (40, 72):
    seen, win, idx = set(), [], []
    for k, i in enumerate(st):
        x = s[i:i + L]
        if x not in seen:
            seen.add(x); win.append(x); idx.append(k)
    isps = np.array([psalm in x for x in win])
    print(f"\n== window {L}: {len(win)} different windows, {isps.sum()} with 'docet manus meas'")
    for name in KEEP:
        t = norm(TEXTS[name]); rng = random.Random(7)
        sh = ["".join(rng.sample(t, len(t))) for _ in range(129)]
        Mb = cdist(sh[:30], win, scorer=LCSseq.similarity, workers=4, dtype=np.uint8).astype(np.float32)
        mu = Mb.mean(0); sd = float(np.sqrt(Mb.var(0).mean())); del Mb
        best = []
        for k in range(30, 129, 11):
            M = cdist(sh[k:k + 11], win, scorer=LCSseq.similarity, workers=4, dtype=np.uint8)
            best += [float(((r - mu) / sd).max()) for r in M]
        z = (cdist([t], win, scorer=LCSseq.similarity, workers=4, dtype=np.uint8)[0] - mu) / sd
        order = np.argsort(-z)
        p = (1 + sum(b >= z[order[0]] - 1e-6 for b in best)) / (1 + len(best))
        rank = 1 + int((z > z[isps].max()).sum())
        print(f"{name:15s} best z {z[order[0]]:5.2f}  shuffles' best: median {np.median(best):5.2f} max {max(best):5.2f}  p={p:.2f}  psalm rank {rank}")
        shown = []
        for j in order:
            if all(abs(idx[j] - q) > 15 for q in shown):
                shown.append(idx[j])
                print(f"      {z[j]:5.2f} {ref[idx[j]]}: {' '.join(W[idx[j]:idx[j] + 11])}")
            if len(shown) == 3:
                break
        sys.stdout.flush()
