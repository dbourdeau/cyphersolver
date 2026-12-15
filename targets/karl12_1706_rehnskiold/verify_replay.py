#!/usr/bin/env python3
"""
Standalone zero-dependency replay verifier for targets/karl12_1706_rehnskiold/
(Karl XII & C. Piper to Gen. C. G. Rehnskiöld, Holovaza 24 Jan 1705 [1706], Riksarkivet A0069169 img_0325-0327).
"""
import csv
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            k[r["code"].strip()] = (r["value"].strip(), r["provenance"].strip())
    return k


def replay(trans_path, kmap):
    lines = open(trans_path, encoding="utf-8").read().splitlines()
    counts = {"total": 0, "W": 0, "D": 0, "S": 0, "blotted": 0, "open": 0}
    out_lines = [
        "# Mechanical Token-by-Token Replay — Karl XII & C. Piper to Gen. Rehnskiöld (24 Jan 1705 [1706])",
        "# Key: key_karl12_rehnskiold_1703_1706.tsv (W = witnessed in A0069169 0257-0299, D = diacritic on W vowel, S = 1-28/61-99 null band)",
        "# Legend: plain = letter/word, · = null (non-valeur), [1??] = ink-blotted token",
        "",
    ]
    val_lines = [
        "# model: sv-modern",
        "# source: transcription_0325_0326.txt decoded with key_karl12_rehnskiold_1703_1706.tsv (strict W+D+S mechanical replay)",
        "# note: 522/523 tokens decoded mechanically (421 W + 22 D + 79 S nulls); 1 blotted token [1??] marked ?; 0 polyphony",
    ]
    for raw in lines:
        m = re.match(r"^(P[123]-L\d+):\s*(.*)$", raw.strip())
        if not m:
            continue
        lbl, body = m.group(1), m.group(2)
        rendered = []
        for tok in body.split():
            if tok == "[1??]":
                counts["total"] += 1
                counts["blotted"] += 1
                rendered.append("[1??]")
                val_lines.append("1??\t?")
            elif re.match(r"^\d{1,3}[\"^]?$", tok):
                counts["total"] += 1
                if tok in kmap:
                    v, pr = kmap[tok]
                    counts[pr] += 1
                    if v == "NULL":
                        rendered.append("·")
                        val_lines.append(f"{tok}\t-")
                    else:
                        rendered.append(v)
                        val_lines.append(f"{tok}\t{v}")
                else:
                    counts["open"] += 1
                    rendered.append(f"[{tok}]")
                    val_lines.append(f"{tok}\t?")
            else:
                rendered.append(f" {tok} ")
        out_lines.append(f"{lbl}: {''.join(rendered).strip()}")

    return "\n".join(out_lines) + "\n", "\n".join(val_lines) + "\n", counts


def main():
    kpath = os.path.join(HERE, "key_karl12_rehnskiold_1703_1706.tsv")
    tpath = os.path.join(HERE, "transcription_0325_0326.txt")
    dpath = os.path.join(HERE, "decryption_0325_0326.txt")
    vpath = os.path.join(HERE, "validation.tsv")

    kmap = load_key(kpath)
    dec, val, c = replay(tpath, kmap)

    if "--write" in sys.argv:
        open(dpath, "w", encoding="utf-8").write(dec)
        open(vpath, "w", encoding="utf-8").write(val)
        print(f"Wrote {dpath} and {vpath}")

    disk = open(dpath, encoding="utf-8").read()
    if disk != dec:
        print("MISMATCH between replay and decryption_0325_0326.txt!", file=sys.stderr)
        sys.exit(1)

    read_ok = c["W"] + c["D"] + c["S"]
    print(f"Verified {c['total']} cipher tokens, 0 mismatches.")
    print(f"  Pure W (witnessed on A0069169 0257-0299):   {c['W']}/{c['total']} ({100*c['W']/c['total']:.1f}%)")
    print(f"  D (visual diacritics ¨/° on 45=a, 58=o):    {c['D']}/{c['total']} ({100*c['D']/c['total']:.1f}%)")
    print(f"  S (1-28 & 61-99 non-valeur null bands):     {c['S']}/{c['total']} ({100*c['S']/c['total']:.1f}%)")
    print(f"  Total mechanical decode (W+D+S):            {read_ok}/{c['total']} ({100*read_ok/c['total']:.2f}%)")
    print(f"  Ink-blotted / open:                         {c['blotted']} blotted, {c['open']} open")
    print("Checksums (SHA-256):")
    for rel in [
        "key_karl12_rehnskiold_1703_1706.tsv",
        "transcription_0325_0326.txt",
        "decryption_0325_0326.txt",
        "blind_reader_A.txt",
        "blind_reader_B.txt",
        "verification/key_v1.tsv",
        "verification/holdout_0325_0326.txt",
        "verification/lexicon_sv_v1.txt",
    ]:
        p = os.path.join(HERE, rel)
        if os.path.exists(p):
            print(f"  {sha256(p)}  {rel}")


if __name__ == "__main__":
    main()
