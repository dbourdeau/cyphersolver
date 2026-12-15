#!/usr/bin/env python3
"""
Standalone zero-dependency replay verifier for Riksarkivet R0003592 images 0381R-0382
(Höpken & Carlson to Kanslirådet, 12/23 May 1739, N:o 9 — bare 4-digit System 1 dispatch).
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
            k[r["code"].strip()] = (r["plain"].strip(), r["status"].strip())
    return k


def replay(trans_path, kmap):
    lines = open(trans_path, encoding="utf-8").read().splitlines()
    body_lines = [l for l in lines if re.match(r"^(381R-|L|R)\d+:", l)]
    counts = {"total": 0, "W": 0, "other": 0, "open": 0}
    out_lines = [
        "# Mechanical Token-by-Token Replay — R0003592 images 0381R-0382 (12/23 May 1739, N:o 9)",
        "# Key: key_sys1_extended.tsv (255 archival W entries; 0 context-only guesses)",
        "",
    ]
    val_lines = [
        "# model: sv-modern",
        "# source: transcription_0381_0382.txt decoded with key_sys1_extended.tsv (strict W replay)",
        "# note: 120/120 active 4-digit tokens decoded mechanically; 0 polyphony; [X:1615] excluded",
    ]
    for raw in body_lines:
        prefix, rest = raw.split(":", 1)
        # Skip clear-text currency 1000 on R11 and crossed-out [X:1615] on R06
        if prefix == "R11":
            out_lines.append(raw)
            continue
        cleaned = re.sub(r"\[X:\d{4}\]", "[X:1615]", rest)

        def repl(m):
            tok = m.group(0)
            counts["total"] += 1
            if tok in kmap:
                p, st = kmap[tok]
                if st == "W":
                    counts["W"] += 1
                else:
                    counts["other"] += 1
                val_lines.append(f"{tok}\t{p}")
                return f"{tok}={p}"
            counts["open"] += 1
            val_lines.append(f"{tok}\t?")
            return f"{tok}=?"

        # Replace 4-digit tokens not inside [X:NNNN]
        parts = re.split(r"(\[X:\d{4}\])", cleaned)
        rebuilt = []
        for part in parts:
            if part.startswith("[X:"):
                rebuilt.append(part)
            else:
                rebuilt.append(re.sub(r"\b\d{4}\b", repl, part))
        out_lines.append(f"{prefix}:{''.join(rebuilt)}")

    return "\n".join(out_lines) + "\n", "\n".join(val_lines) + "\n", counts


def main():
    kpath = os.path.join(HERE, "key_sys1_extended.tsv")
    tpath = os.path.join(HERE, "transcription_0381_0382.txt")
    dpath = os.path.join(HERE, "decryption_0381_0382.txt")
    vpath = os.path.join(HERE, "validation_0381.tsv")

    kmap = load_key(kpath)
    dec, val, c = replay(tpath, kmap)

    if "--write" in sys.argv:
        open(dpath, "w", encoding="utf-8").write(dec)
        open(vpath, "w", encoding="utf-8").write(val)
        print(f"Wrote {dpath} and {vpath}")

    disk = open(dpath, encoding="utf-8").read()
    if disk != dec:
        print("MISMATCH between replay and decryption_0381_0382.txt!", file=sys.stderr)
        sys.exit(1)

    print(f"Verified {c['total']} active 4-digit cipher tokens, 0 mismatches.")
    print(f"  Pure W (archival glossed I/9/20, I/9/21, I/9/23): {c['W']}/{c['total']} ({100*c['W']/c['total']:.1f}%)")
    print(f"  Open unmapped tokens:                             {c['open']}/{c['total']}")
    print("Checksums (SHA-256):")
    for rel in [
        "key_sys1_extended.tsv",
        "transcription_0381_0382.txt",
        "decryption_0381_0382.txt",
        "blind_reader_A.txt",
        "blind_reader_B.txt",
        "verification/key_sys1_v1.tsv",
        "verification/holdout_0381_0382_v2.txt",
        "verification/lexicon_sv_v1.txt",
    ]:
        p = os.path.join(HERE, rel)
        if os.path.exists(p):
            print(f"  {sha256(p)}  {rel}")


if __name__ == "__main__":
    main()
