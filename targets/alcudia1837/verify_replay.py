#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/alcudia1837 (cat. #2425).

Reconstructs both 25-letter Vigenere tableaux directly from:
  - 25-letter Spanish alphabet: a b c d e f g h i j k l m n o p q r s t u v x y z (no w, no ñ)
  - May 1837 keyword (Dispatch No. 728 + Triplicado): BABILONICO (10 letters)
  - Sept 1837 keyword (announced at end of No. 728): AMABILISIMO (11 letters)
  - Formula: C = (P + K) mod 25  <=>  P = (C - K) mod 25

Verifies:
  1. Exact match of key_babilonico.tsv (250 rows), key_amabilisimo.tsv (275 rows),
     and verification/key_amabilisimo_v1.tsv (275 rows) against the formula.
  2. Exact token-by-token replay of transcription.txt (65 segments, 1,090 cipher characters).
  3. Exact word-by-word replay of reading_words.tsv (232 words) with 1:1 token conservation.
  4. Summary of verification/RESULT_v1.json, RESULT_v2.json, and RESULT_v3.json (VALIDATED).
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "abcdefghijklmnopqrstuvxyz"
A2I = {c: i for i, c in enumerate(ALPH)}


def build_tableau(kw):
    kidx = [A2I[c] for c in kw]
    return {f"{ph:02d}_{c}": ALPH[(ci - kidx[ph]) % 25] for ph in range(len(kw)) for ci, c in enumerate(ALPH)}


def load_tsv_key(path):
    out = {}
    with open(path, encoding="utf-8") as f:
        for ln in f:
            ln = ln.rstrip("\r\n")
            if not ln or ln.startswith("#"):
                continue
            c, v = ln.split("\t")[:2]
            out[c] = v
    return out


def main():
    mismatches = 0
    tbls = {
        "BABILONICO": build_tableau("babilonico"),
        "AMABILISIMO": build_tableau("amabilisimo"),
    }

    for rel, kname in (
        ("key_babilonico.tsv", "BABILONICO"),
        ("key_amabilisimo.tsv", "AMABILISIMO"),
        (os.path.join("verification", "key_amabilisimo_v1.tsv"), "AMABILISIMO"),
    ):
        loaded = load_tsv_key(os.path.join(HERE, rel))
        if loaded != tbls[kname]:
            print(f"FAIL: {rel} differs from deterministic {kname} tableau")
            mismatches += 1
        else:
            print(f"OK  : {rel} matches {len(loaded)}/{len(tbls[kname])} deterministic {kname} entries")

    # Replay transcription.txt
    streams = collections.defaultdict(list)
    seg_count = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for ln in f:
            if not ln.strip() or ln.startswith("#"):
                continue
            disp, kname, seg_id, pg, line, ph_s, ct, _note = ln.rstrip("\r\n").split("\t")
            seg_count += 1
            ph = int(ph_s)
            L = len(kname)
            t = tbls[kname]
            for c in ct:
                code = f"{ph:02d}_{c}"
                streams[disp].append((seg_id, kname, code, t[code]))
                ph = (ph + 1) % L

    tot_chars = sum(len(v) for v in streams.values())
    print(f"OK  : transcription.txt replayed ({seg_count} segments, {tot_chars} cipher chars)")

    # Replay reading_words.tsv
    by_disp = collections.defaultdict(list)
    cls_all = collections.Counter()
    cls_disp = collections.defaultdict(collections.Counter)
    with open(os.path.join(HERE, "reading_words.tsv"), encoding="utf-8") as f:
        header = f.readline().rstrip("\r\n").split("\t")
        assert header == [
            "dispatch", "keyword", "word_idx", "segments", "cipher_indexed",
            "raw_decode", "canonical_es", "class", "note",
        ]
        for ln in f:
            if not ln.strip():
                continue
            disp, kname, widx, segs, cidx, raw_dec, canon, cls, _note = ln.rstrip("\r\n").split("\t")
            t = tbls[kname]
            replayed = "".join(t[tok] for tok in cidx.split())
            if replayed != raw_dec:
                print(f"FAIL: {disp} word {widx}: expected {raw_dec!r}, got {replayed!r}")
                mismatches += 1
            by_disp[disp].append((cidx.split(), replayed))
            cls_all[cls] += 1
            cls_disp[disp][cls] += 1

    for disp in ("d728", "d746_p1", "d750_h3", "d752"):
        s_codes = [x[2] for x in streams[disp]]
        w_codes = [c for codes, _ in by_disp[disp] for c in codes]
        if s_codes != w_codes:
            print(f"FAIL: token stream mismatch in {disp} ({len(s_codes)} vs {len(w_codes)})")
            mismatches += 1
        else:
            print(f"OK  : {disp:7s}: {len(w_codes):3d}/{len(s_codes):3d} chars conserved 1:1 across {len(by_disp[disp]):2d} words")

    tot_w = sum(cls_all.values())
    rd_w = cls_all["W"] + cls_all["W_typo"]
    print(
        f"WORDS: {tot_w} total | W={cls_all['W']} ({cls_all['W']/tot_w:.2%}) | "
        f"W_typo={cls_all['W_typo']} ({cls_all['W_typo']/tot_w:.2%}) | "
        f"HOLE={cls_all['HOLE']} ({cls_all['HOLE']/tot_w:.2%}) | "
        f"READ(W+W_typo)={rd_w}/{tot_w} ({rd_w/tot_w:.2%})"
    )
    for disp in ("d728", "d746_p1", "d750_h3", "d752"):
        c = cls_disp[disp]
        t = sum(c.values()); r = c["W"] + c["W_typo"]
        print(f"  {disp:7s}: {r}/{t} ({r/t:.2%}) [W={c['W']}, W_typo={c['W_typo']}, HOLE={c['HOLE']}]")

    for rname in ("RESULT_v1.json", "RESULT_v2.json", "RESULT_v3.json"):
        r = json.load(open(os.path.join(HERE, "verification", rname), encoding="utf-8"))
        print(
            f"HOLDOUT {rname}: verdict={r['verdict']} score={r['score']:.4f} "
            f"best_ctrl={r['controls']['best']:.4f} z={r['z']:.2f} "
            f"controls={r['controls']['at_or_above_real']}/{r['controls']['n']}"
        )

    print(f"MISMATCHES: {mismatches}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
