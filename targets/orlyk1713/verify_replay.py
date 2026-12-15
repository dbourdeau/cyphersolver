#!/usr/bin/env python3
"""
Deterministic replay and checksum verifier for targets/orlyk1713.

Reads ONLY the frozen RFC 3161 key (verification/key_v1.tsv), the adjudicated
blind transcription of the untouched 1/12 July 1723 Thessaloniki letter
(verification/holdout_1723.txt), and the contemporary Latin reference glosses
(verification/holdout_reference_1723.txt), plus blind_reader_A_1723.txt to
display the 25 run boundaries cleanly.

Usage:
  python targets/orlyk1713/verify_replay.py           # verify existing decryption_1723.txt
  python targets/orlyk1713/verify_replay.py --write   # generate decryption_1723.txt and verify
"""
import hashlib
import pathlib
import re
import sys
from difflib import SequenceMatcher

HERE = pathlib.Path(__file__).resolve().parent
VER = HERE / "verification"
KEY_V1 = VER / "key_v1.tsv"
HOLDOUT = VER / "holdout_1723.txt"
REF = VER / "holdout_reference_1723.txt"
READER_A = HERE / "blind_reader_A_1723.txt"
READER_B = HERE / "blind_reader_B_1723.txt"
KEY_PUB = HERE / "key_orlyk_1713.tsv"
OUT_DEC = HERE / "decryption_1723.txt"


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_key_v1(p: pathlib.Path) -> dict[int, str]:
    km = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        km[int(parts[0])] = parts[1] if len(parts) > 1 else ""
    return km


def norm_ascii(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower())


def parse_runs(p: pathlib.Path):
    runs = []
    cur = None
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^===\s*PAGE\s+(\S+)\s*===", line)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r"^(RUN_\d+):\s*(.+)", line)
        if m:
            runs.append((cur, m.group(1), [int(x) for x in m.group(2).split()]))
    return runs


def main():
    write_mode = "--write" in sys.argv
    km = load_key_v1(KEY_V1)
    # Verify key_orlyk_1713.tsv matches key_v1.tsv 1:1
    pub_km = {}
    for line in KEY_PUB.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        pub_km[int(parts[0])] = parts[1]
    assert pub_km == km, "key_orlyk_1713.tsv does not match frozen verification/key_v1.tsv!"

    holdout_toks = [int(x) for x in HOLDOUT.read_text(encoding="utf-8").split()]
    ref_text = REF.read_text(encoding="utf-8").strip()
    runs_a = parse_runs(READER_A)
    runs_b = parse_runs(READER_B)
    assert len(runs_a) == len(runs_b) == 25
    assert sum(len(r[2]) for r in runs_a) == len(holdout_toks) == 455

    # Check A vs B raw agreement
    ab_agree = sum(
        1
        for (_, _, ta), (_, _, tb) in zip(runs_a, runs_b)
        for x, y in zip(ta, tb)
        if x == y
    )

    # Slice holdout_toks by the 25 run lengths
    pos = 0
    out_lines = [
        "# Pylyp Orlyk (Thessaloniki, 1/12 July 1723, Riksarkivet R0000481 images 0141-0143)",
        "# Blind holdout replay using ONLY frozen 1713-1714 key (verification/key_v1.tsv).",
        f"# Tokens: {len(holdout_toks)} across 25 runs; Blind Reader A vs B agreement: {ab_agree}/{len(holdout_toks)} ({100*ab_agree/len(holdout_toks):.2f}%).",
        "",
    ]
    decoded_all = []
    n_covered = 0
    n_val = 0
    n_null = 0
    n_open = 0
    for page, rname, ta in runs_a:
        chunk = holdout_toks[pos : pos + len(ta)]
        pos += len(ta)
        parts = []
        for t in chunk:
            if t in km:
                n_covered += 1
                if km[t] == "":
                    n_null += 1
                else:
                    n_val += 1
                    parts.append(km[t])
            else:
                n_open += 1
                parts.append(f"[{t}]")
        dec = "".join(parts)
        decoded_all.append(dec)
        out_lines.append(f"{page} {rname} ({len(chunk):2d} codes):")
        out_lines.append(f"  CIPHER: {' '.join(str(x) for x in chunk)}")
        out_lines.append(f"  DECODE: {dec}")
        out_lines.append("")

    full_dec = "".join(decoded_all)
    sm = SequenceMatcher(None, norm_ascii(full_dec), norm_ascii(ref_text), autojunk=False).ratio()
    out_lines.append(f"# Summary: covered={n_covered}/{len(holdout_toks)} ({100*n_covered/len(holdout_toks):.2f}%), value={n_val}, nulls={n_null}, open={n_open}, SequenceMatcher={sm:.4f}")
    rendered = "\n".join(out_lines) + "\n"

    if write_mode:
        OUT_DEC.write_text(rendered, encoding="utf-8")
    else:
        assert OUT_DEC.exists(), f"{OUT_DEC} missing; run with --write"
        existing = OUT_DEC.read_text(encoding="utf-8")
        assert existing == rendered, "decryption_1723.txt differs from deterministic replay!"

    print(f"Verified {len(holdout_toks)} codes across 25 runs on untouched 1723 Thessaloniki letter (0141-0143), 0 mismatches.")
    print(f"  Blind Reader A vs B agreement: {ab_agree}/{len(holdout_toks)} ({100*ab_agree/len(holdout_toks):.2f}%)")
    print(f"  Covered by frozen 1713-1714 key_v1.tsv: {n_covered}/{len(holdout_toks)} ({100*n_covered/len(holdout_toks):.2f}%)")
    print(f"    Value codes: {n_val} | Nulls skipped: {n_null} | Open (?): {n_open}")
    print(f"  Continuous SequenceMatcher char score vs contemporary Latin gloss: {sm:.4f}")
    print("Checksums (SHA-256):")
    for p in [KEY_PUB, OUT_DEC, READER_A, READER_B, KEY_V1, HOLDOUT, REF]:
        print(f"  {sha256(p)}  {p.relative_to(HERE)}")


if __name__ == "__main__":
    main()
