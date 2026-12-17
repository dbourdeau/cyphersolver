#!/usr/bin/env python3
"""
Standalone zero-dependency replay verifier for Catalogue #6163 (targets/rigsarkivet_6163).
Intercepted Swedish diplomatic dispatch in 4-digit Royal Chancery cipher (1716-1718;
identified as Commission Secretary Joachim Fredrik Preis, The Hague, 1717 -> Baron H. G. von Mullern).

Verifies:
  1. Replays transcription_6163.txt token-by-token under key_mullern_1715.tsv.
  2. Confirms 0 mismatches against decryption_6163.txt.
  3. Reports exact token coverage for W (glossed 40006088/40006086), W+S (+1 grid homophones), and W+S+I.
  4. Records SHA-256 checksums of key, transcription, and verification lexicon files.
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
    kmap = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            kmap[r["code"].strip()] = (r["value"].strip(), r["provenance"].strip())
    return kmap


def replay_text(trans_path, kmap):
    lines = [l for l in open(trans_path, encoding="utf-8").read().splitlines() if not l.startswith("#")]
    counts = {"total": 0, "W": 0, "S": 0, "I": 0, "open": 0}
    out_blocks = {}
    for side in ("L", "R"):
        cleaned = [re.sub(r"^[LR]\d+:\s*", "", l.strip()) for l in lines if l.startswith(side)]
        full = ""
        for i, s in enumerate(cleaned):
            if i == 0:
                full = s
            elif full and (full[-1].isdigit() or full[-1] == "?") and s and (s[0].isdigit() or s[0] == "?"):
                full += s
            else:
                full += " " + s

        def repl(m):
            run = m.group(0)
            pref = ""
            if side == "R" and m.start() == 0 and len(run) % 4 == 2:
                pref = f"[?{run[:2]}] "
                run = run[2:]
            suff = ""
            if len(run) % 4 != 0:
                rem = len(run) % 4
                suff = f" [{run[-rem:]}?]"
                run = run[:-rem]
            toks = []
            for j in range(0, len(run), 4):
                g = run[j:j + 4]
                counts["total"] += 1
                if g in kmap:
                    v, pr = kmap[g]
                    counts[pr] += 1
                    if pr == "W":
                        toks.append(v)
                    elif pr == "S":
                        toks.append(f"<{v}>")
                    else:
                        toks.append(f"{{{v or 'NULL'}}}")
                else:
                    counts["open"] += 1
                    toks.append(f"[{g}]")
            return "( " + pref + " ".join(toks) + suff + " )"

        out_blocks[side] = re.sub(r"[0-9?]+", repl, full)

    replayed = (
        "# Mechanical Token-by-Token Replay — Catalogue #6163 (ArkivDigital AID v258798.b3850)\n"
        "# Legend: plain = W (glossed on 40006088/40006086), <x> = S (+1 grid homophone), {x} = I (context-inferred hole), [NNNN] = open\n\n"
        "=== LEFT ===\n" + out_blocks["L"] + "\n\n"
        "=== RIGHT ===\n" + out_blocks["R"] + "\n"
    )
    return replayed, counts


def main():
    kpath = os.path.join(HERE, "key_mullern_1715.tsv")
    tpath = os.path.join(HERE, "transcription_6163.txt")
    dpath = os.path.join(HERE, "decryption_6163.txt")
    kmap = load_key(kpath)
    replayed, c = replay_text(tpath, kmap)

    if "--write" in sys.argv:
        with open(dpath, "w", encoding="utf-8", newline="\n") as f:
            f.write(replayed)
        print(f"Wrote {dpath}")

    expected = open(dpath, encoding="utf-8").read()
    mismatches = 0 if replayed == expected else 1
    tot = c["total"]
    print(f"Verified {tot} 4-digit cipher tokens, {mismatches} mismatches.")
    print(f"  Pure W (glossed 40006088/40006086):         {c['W']}/{tot} ({100*c['W']/tot:.1f}%)")
    print(f"  W + S (+1 homophone pairs on +2 grid):      {c['W']+c['S']}/{tot} ({100*(c['W']+c['S'])/tot:.1f}%)")
    print(f"  W + S + I (incl. 31 context-inferred/null): {c['W']+c['S']+c['I']}/{tot} ({100*(c['W']+c['S']+c['I'])/tot:.1f}%)")
    print(f"  Open unmapped tokens:                       {c['open']}/{tot} ({100*c['open']/tot:.1f}%)")
    print("Checksums (SHA-256):")
    for rel in [
        "key_mullern_1715.tsv",
        "transcription_6163.txt",
        "decryption_6163.txt",
        "verification/key_v1.tsv",
        "verification/holdout_v1.txt",
        "verification/lexicon_sv_v1.txt",
    ]:
        fp = os.path.join(HERE, rel)
        if os.path.exists(fp):
            print(f"  {sha256(fp)}  {rel}")
    sv_gz = os.path.normpath(os.path.join(HERE, "..", "..", "lang", "lexicons", "sv.json.gz"))
    if os.path.exists(sv_gz):
        print(f"  {sha256(sv_gz)}  ../../lang/lexicons/sv.json.gz")
    if mismatches:
        sys.exit(1)


if __name__ == "__main__":
    main()
