"""Deterministic mechanical replay and word-ledger verification for targets/riksarkivet4284.

Applies the archival DECODE R4325 alphabet strip (moulekhi2026/key.json) unchanged
to transcription_verified.txt, verifies byte-for-byte match with decryption_verified.txt,
and checks the strict cipher-word count in word_ledger.tsv (zero values borrowed from
the 1888 printed parallel text).

Usage:
    python3 targets/riksarkivet4284/verify_replay.py
    python3 targets/riksarkivet4284/verify_replay.py --write
"""
import argparse
import json
import re
import sys
from pathlib import Path

T = Path(__file__).resolve().parent


def decode_lines(tr_path: Path, key: dict[str, str]) -> tuple[str, int, int, list[tuple[str, str]]]:
    out_lines = [
        "# Unedited mechanical output of DECODE R4325 alphabet strip (moulekhi2026/key.json)",
        "# applied to transcription_verified.txt. <n> = unmapped word code / damaged token; [...] = clear Latin.",
    ]
    total = 0
    mapped = 0
    unmapped: list[tuple[str, str]] = []
    for line in tr_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        prefix, body = line.split(":", 1)
        toks = re.findall(r"\[[^\]]+\]|\S+", body)
        pieces = []
        for t in toks:
            if t.startswith("["):
                pieces.append(" " + t + " ")
            else:
                total += 1
                if t in key:
                    mapped += 1
                    pieces.append(key[t])
                else:
                    pieces.append(f"<{t}>")
                    unmapped.append((prefix, t))
        out_lines.append(f"{prefix}: " + re.sub(r"\s+", " ", "".join(pieces)).strip())
    return "\n".join(out_lines) + "\n", total, mapped, unmapped


def check_ledger(path: Path) -> tuple[int, int]:
    r_cnt = 0
    h_cnt = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        st = parts[2]
        if st == "R":
            r_cnt += 1
        elif st == "H":
            h_cnt += 1
        else:
            raise ValueError(f"Bad status {st!r}")
    return r_cnt, r_cnt + h_cnt


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_verified.txt")
    args = ap.parse_args()

    key = json.loads((T / "moulekhi2026/key.json").read_text(encoding="utf-8"))["alphabet"]
    rendered, total, mapped, unmapped = decode_lines(T / "transcription_verified.txt", key)
    dec_path = T / "decryption_verified.txt"
    if args.write:
        dec_path.write_text(rendered, encoding="utf-8")

    if not dec_path.exists():
        print("FAIL: decryption_verified.txt missing (run with --write)", file=sys.stderr)
        return 1
    if dec_path.read_text(encoding="utf-8") != rendered:
        print("FAIL: decryption_verified.txt does not match mechanical decode", file=sys.stderr)
        return 1

    r_cnt, n_cnt = check_ledger(T / "word_ledger.tsv")
    print(f"Tokens mapped by R4325 alphabet strip: {mapped}/{total} ({100*mapped/total:.2f}%)")
    print(f"Unmapped code occurrences ({len(unmapped)}): {unmapped}")
    print(f"Strict cipher words read: {r_cnt}/{n_cnt} ({100*r_cnt/n_cnt:.2f}%), {n_cnt - r_cnt} holes")
    assert (total, mapped) == (761, 743), f"Unexpected token tally: {mapped}/{total}"
    assert (r_cnt, n_cnt) == (127, 158), f"Unexpected word tally: {r_cnt}/{n_cnt}"
    print("OK: mechanical decode and word ledger verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
