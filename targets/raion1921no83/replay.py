#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #12104 (RAION 83, w=19, 6 July 1921).

Requires only Python 3 standard library + numpy, plus the strictly external frozen
Russian 4-gram language model from targets/swet1921/dvp.u32.gz.
Exits with status 0 iff both the raw blind (N=378) and scan-verified (N=379)
columnar decryptions, key dimensions, and external DVP 4-gram scores match exactly.
"""
import gzip
import json
import os
import re
import sys
import numpy as np

MAP1 = {
    'a':0,'b':1,'v':2,'w':2,'g':3,'d':4,'e':5,'j':6,'z':7,'i':8,'k':9,'l':10,
    'm':11,'n':12,'o':13,'p':14,'r':15,'s':16,'t':17,'u':18,'f':19,'h':20,
    'c':21,'q':26,'y':25,'x':20
}

def find_dvp():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [
        os.path.join(here, "..", "swet1921", "dvp.u32.gz"),
        os.path.join(here, "dvp.u32.gz"),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921\dvp.u32.gz",
    ]
    if len(sys.argv) > 1:
        p = sys.argv[1]
        cands.insert(0, os.path.join(p, "dvp.u32.gz") if os.path.isdir(p) else p)
    for c in cands:
        if os.path.isfile(c):
            return c
    raise FileNotFoundError("Could not locate external frozen dvp.u32.gz; pass path as argv[1].")

def load_logp4(path):
    raw = np.frombuffer(gzip.decompress(open(path, "rb").read()), dtype="<u4")
    h, start = raw[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)
    return np.log(prob[4]).astype(np.float32)

def score_text(pt, logp4):
    cyr = []
    i = 0; n = len(pt)
    while i < n:
        if pt[i:i+4] == "tsch": cyr.append(22); i += 4; continue
        if pt[i:i+3] == "sch":  cyr.append(23); i += 3; continue
        if i + 1 < n:
            dg = pt[i:i+2]
            if dg == "ch": cyr.append(22); i += 2; continue
            if dg == "sh": cyr.append(23); i += 2; continue
            if dg == "zh": cyr.append(6);  i += 2; continue
            if dg == "kh": cyr.append(20); i += 2; continue
            if dg == "ts": cyr.append(21); i += 2; continue
            if dg in ("ia", "ya"): cyr.append(29); i += 2; continue
            if dg in ("iu", "yu"): cyr.append(28); i += 2; continue
        cyr.append(MAP1[pt[i]]); i += 1
    tot = 0.0
    for k in range(len(cyr) - 3):
        idx = ((cyr[k]*30 + cyr[k+1])*30 + cyr[k+2])*30 + cyr[k+3]
        tot += float(logp4[idx])
    return tot / (len(cyr) - 3)

def decrypt_columnar(ct, b2c):
    n = len(ct); w = len(b2c); H, rem = divmod(n, w)
    grid = [''] * n
    pos = 0
    for b in range(w):
        col = b2c[b]
        clen = H + (1 if col < rem else 0)
        for r in range(clen):
            grid[col + r * w] = ct[pos]; pos += 1
    assert pos == n
    return "".join(grid)

def extract_block(text, marker):
    sec = text.split(marker)[1].split("\n\n")[0]
    lines = [ln.strip() for ln in sec.splitlines() if ln.strip() and not ln.startswith("Note:")]
    return "".join(re.findall(r"[a-z]+", " ".join(lines).lower()))

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    key = json.load(open(os.path.join(here, "key.json"), encoding="utf-8"))
    tr = open(os.path.join(here, "transcription.txt"), encoding="utf-8").read()
    logp4 = load_logp4(find_dvp())

    ct_raw = extract_block(tr, "Raw blind body transcription (research/hunt_2026-12-22/wbh_a/transcripts/r19.passA.txt, excluding system word 'ragon', 76 groups, 378 letters):")
    ct_scan = extract_block(tr, "Scan-verified body transcription (CAW-WBH I.301.8.660 part 2, PDF pp. 21-22, 76 groups, 379 letters):")
    assert len(ct_raw) == 378, f"Expected 378 raw chars, got {len(ct_raw)}"
    assert len(ct_scan) == 379, f"Expected 379 scan chars, got {len(ct_scan)}"

    b2c_raw = key["raw_blind_378_readout_order_0based_block_to_col"]
    b2c_scan = key["readout_order_0based_block_to_col"]
    assert sorted(b2c_raw) == list(range(19))
    assert sorted(b2c_scan) == list(range(19))

    pt_raw = decrypt_columnar(ct_raw, b2c_raw)
    pt_scan = decrypt_columnar(ct_scan, b2c_scan)
    sc_raw = score_text(pt_raw, logp4)
    sc_scan = score_text(pt_scan, logp4)

    expected_scan = (
        "desiatogoiiuliavykhoditpetrogradavrevelqparokhodkrasnogokreotatransdaltstopsaglasheniiusaragapo"
        "dgotovqteobradnogvreisagruzstopjelotelqnootpravitglekarsbvakhimikaliiivoobssegruzyiueiusziekhot"
        "qvtdalemnoeotnosheniekdeiotelqnoetikrvsnoyokrcstastopeslitakovykhnedvstotorhuopoproduiteotpravs"
        "tqidrugieginzyfbedvarutelqnsreregovorivbrodovskimisaragaiizushirvoprasadnakonedetaiashumasttpt"
    )
    assert pt_scan == expected_scan, "Scan-verified plaintext mismatch!"
    assert abs(sc_raw - (-3.544677)) < 1e-4, f"Raw score drift: {sc_raw}"
    assert abs(sc_scan - (-3.205562)) < 1e-4, f"Scan score drift: {sc_scan}"

    print("REPLAY VERIFICATION PASSED (Catalogue #12104 · RAION 83 · w=19)")
    print(f"  Raw blind (N=378):     score = {sc_raw:+.6f}")
    print(f"  Scan-verified (N=379): score = {sc_scan:+.6f}")
    print(f"  Plaintext (opening):   {pt_scan[:95]}")
    print(f"  Plaintext (closing):   {pt_scan[-95:]}")

if __name__ == "__main__":
    main()
