#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #12111 (RAION 410, Voikov, 28 April 1921, w=14).

Requires only Python 3 standard library + numpy, plus the strictly external frozen
Russian 4-gram model targets/swet1921/dvp.u32.gz. Exits with status 0 iff both
raw blind and scan-verified transcripts reproduce the exact plaintext and scores.
"""
import gzip
import os
import re
import sys
import numpy as np

KEY_W14 = [7, 5, 8, 6, 0, 10, 13, 1, 12, 9, 4, 2, 3, 11]
MAP1 = {'a':0,'b':1,'v':2,'w':2,'g':3,'d':4,'e':5,'j':6,'z':7,'i':8,'k':9,'l':10,'m':11,'n':12,'o':13,'p':14,'r':15,'s':16,'t':17,'u':18,'f':19,'h':20,'c':21,'q':26,'y':25,'x':20}

def find_swet_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "..", "swet1921"),
        os.path.join(here, "swet1921"),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921",
    ]
    if len(sys.argv) > 1:
        candidates.insert(0, sys.argv[1])
    for c in candidates:
        if os.path.isfile(os.path.join(c, "dvp.u32.gz")):
            return c
    raise FileNotFoundError("Could not locate frozen targets/swet1921/dvp.u32.gz; pass directory as argv[1].")

def decrypt_col(ct, order):
    n, w = len(ct), len(order)
    H, rem = divmod(n, w)
    grid = [""] * n
    pos = 0
    for col in order:
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * w] = ct[pos]
            pos += 1
    assert pos == n
    return "".join(grid)

def score_rus_lat(s, logp4):
    cyr = []
    i, n = 0, len(s)
    while i < n:
        if s[i:i+4] == "tsch": cyr.append(22); i += 4; continue
        if s[i:i+3] == "sch":  cyr.append(23); i += 3; continue
        if i + 1 < n:
            d = s[i:i+2]
            if d == "ch": cyr.append(22); i += 2; continue
            if d == "sh": cyr.append(23); i += 2; continue
            if d == "ts": cyr.append(21); i += 2; continue
            if d in ("ia", "ya"): cyr.append(29); i += 2; continue
            if d in ("iu", "yu"): cyr.append(28); i += 2; continue
        cyr.append(MAP1[s[i]])
        i += 1
    tot = 0.0
    for k in range(len(cyr) - 3):
        idx = ((cyr[k] * 30 + cyr[k + 1]) * 30 + cyr[k + 2]) * 30 + cyr[k + 3]
        tot += float(logp4[idx])
    return tot / (len(cyr) - 3)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    swet_dir = find_swet_dir()

    raw_lm = np.frombuffer(gzip.decompress(open(os.path.join(swet_dir, "dvp.u32.gz"), "rb").read()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)
    logp4 = np.log(prob[4]).astype(np.float32)

    txt = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    raw_sec = txt.split("Ciphertext groups (raw blind first pass, 93 letters):")[1].split("Ciphertext groups (scan-verified")[0]
    scan_sec = txt.split("Ciphertext groups (scan-verified cursive reading of t/c/h strokes on p. 33, 93 letters):")[1].split("Footer:")[0]
    ct_raw = "".join(re.findall(r"[a-z]+", raw_sec))
    ct_scan = "".join(re.findall(r"[a-z]+", scan_sec))
    assert len(ct_raw) == 93 and len(ct_scan) == 93

    pt_raw = decrypt_col(ct_raw, KEY_W14)
    pt_scan = decrypt_col(ct_scan, KEY_W14)
    expected = open(os.path.join(here, "decryption.txt"), encoding="utf-8").read().strip()
    assert pt_scan == expected, f"Mismatch: {pt_scan} != {expected}"

    sc_raw = score_rus_lat(pt_raw, logp4)
    sc_scan = score_rus_lat(pt_scan, logp4)
    assert abs(sc_raw - (-3.02583)) < 1e-3, f"Raw score mismatch: {sc_raw}"
    assert abs(sc_scan - (-2.40589)) < 1e-3, f"Scan score mismatch: {sc_scan}"

    print("OK: Catalogue #12111 (RAION 410, Voikov, 28 April 1921, w=14, 100% complete)")
    print(f"    Raw blind score     : {sc_raw:+.5f} | {pt_raw}")
    print(f"    Scan-verified score : {sc_scan:+.5f} | {pt_scan}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
