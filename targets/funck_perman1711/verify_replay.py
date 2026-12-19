#!/usr/bin/env python3
"""
Deterministic replay and checksum verifier for targets/funck_perman1711.

Reads ONLY the frozen RFC 3161 key (verification/key_v1.tsv), the adjudicated
blind transcription of Thomas Funck's untouched 1711 dispatch
(verification/holdout_0070.txt), and the contemporary Swedish reference gloss
(verification/holdout_reference_0070.txt), plus blind_reader_A_0070.txt and
blind_reader_B_0070.txt to display the 18 run boundaries and A/B agreement.

Usage:
  python targets/funck_perman1711/verify_replay.py           # verify decryption_0070.txt
  python targets/funck_perman1711/verify_replay.py --write   # generate and verify
"""
import hashlib
import pathlib
import re
import sys
from difflib import SequenceMatcher

HERE = pathlib.Path(__file__).resolve().parent
VER = HERE / "verification"
KEY_V1 = VER / "key_v1.tsv"
HOLDOUT = VER / "holdout_0070.txt"
REF = VER / "holdout_reference_0070.txt"
READER_A = HERE / "blind_reader_A_0070.txt"
READER_B = HERE / "blind_reader_B_0070.txt"
KEY_PUB = HERE / "key_funck_perman_1711.tsv"
OUT_DEC = HERE / "decryption_0070.txt"


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_key_v1(p: pathlib.Path) -> dict[int, str]:
    km = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        c_s, v = line.split("\t", 1)
        km[int(c_s)] = v
    return km


def norm_sv(s: str) -> str:
    return re.sub(r"[^a-zåäö]", "", s.lower())


def norm_ascii(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower())


def parse_runs(p: pathlib.Path):
    runs = []
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(RUN_\d+):\s*(.+)", line)
        if m:
            runs.append((m.group(1), m.group(2).strip().split()))
    return runs


def main():
    write_mode = "--write" in sys.argv
    km = load_key_v1(KEY_V1)
    pub_km = {}
    for line in KEY_PUB.read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            parts = line.split("\t")
            pub_km[int(parts[0])] = parts[1]
    assert pub_km == km, "key_funck_perman_1711.tsv does not match frozen verification/key_v1.tsv!"

    holdout_toks = [int(x) for x in HOLDOUT.read_text(encoding="utf-8").split()]
    ref_text = REF.read_text(encoding="utf-8").strip()
    runs_a = parse_runs(READER_A)
    runs_b = parse_runs(READER_B)
    assert len(runs_a) == len(runs_b) == 18
    assert sum(len(r[1]) for r in runs_a) == len(holdout_toks) == 305

    ab_agree = sum(
        1
        for (_, ta), (_, tb) in zip(runs_a, runs_b)
        for x, y in zip(ta, tb)
        if x == y
    )

    pos = 0
    out_lines = [
        "# Thomas Funck (Constantinople, 1711, Riksarkivet 40006065 images 0070L-0070R)",
        "# Blind holdout replay using ONLY frozen 1711 Perman/Funck/Müllern key (verification/key_v1.tsv).",
        f"# Tokens: {len(holdout_toks)} across 18 runs; Blind Reader A vs B agreement: {ab_agree}/{len(holdout_toks)} ({100*ab_agree/len(holdout_toks):.2f}%).",
        "",
    ]
    dec_all = []
    n_cov = 0
    n_open = 0
    for rname, ta in runs_a:
        chunk = holdout_toks[pos : pos + len(ta)]
        pos += len(ta)
        parts = []
        for t in chunk:
            if t in km:
                n_cov += 1
                parts.append(km[t])
            else:
                n_open += 1
                parts.append(f"[{t}]")
        dec = "".join(parts)
        dec_all.append(dec)
        out_lines.append(f"{rname} ({len(chunk):2d} codes):")
        out_lines.append(f"  CIPHER: {' '.join(str(x) for x in chunk)}")
        out_lines.append(f"  DECODE: {dec}")
        out_lines.append("")

    full_dec = "".join(dec_all)
    sm_ascii = SequenceMatcher(None, norm_ascii(full_dec), norm_ascii(ref_text), autojunk=False).ratio()
    sm_sv = SequenceMatcher(None, norm_sv(full_dec), norm_sv(ref_text), autojunk=False).ratio()
    out_lines.append(
        f"# Summary: covered={n_cov}/{len(holdout_toks)} ({100*n_cov/len(holdout_toks):.2f}%), "
        f"open={n_open}, SM(ascii)={sm_ascii:.4f}, SM(sv åäö)={sm_sv:.4f}"
    )
    rendered = "\n".join(out_lines) + "\n"

    if write_mode:
        OUT_DEC.write_text(rendered, encoding="utf-8")
    else:
        assert OUT_DEC.exists(), f"{OUT_DEC} missing; run with --write"
        assert OUT_DEC.read_text(encoding="utf-8") == rendered, "decryption_0070.txt differs from deterministic replay!"

    print(f"Verified {len(holdout_toks)} codes across 18 runs on untouched Funck 1711 dispatch (0070L-0070R), 0 mismatches.")
    print(f"  Blind Reader A vs B agreement: {ab_agree}/{len(holdout_toks)} ({100*ab_agree/len(holdout_toks):.2f}%)")
    print(f"  Covered by frozen key_v1.tsv: {n_cov}/{len(holdout_toks)} ({100*n_cov/len(holdout_toks):.2f}%, open: {n_open})")
    print(f"  Continuous SequenceMatcher: {sm_ascii:.4f} (ASCII) | {sm_sv:.4f} (Swedish åäö kept)")
    print("Checksums (SHA-256):")
    for p in [KEY_PUB, OUT_DEC, READER_A, READER_B, KEY_V1, HOLDOUT, REF]:
        print(f"  {sha256(p)}  {p.relative_to(HERE)}")


if __name__ == "__main__":
    main()
