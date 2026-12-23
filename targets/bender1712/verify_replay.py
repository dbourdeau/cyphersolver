"""Deterministic verification and mechanical decryption for targets/bender1712.

Applies key_bender1712.tsv (period glosses on A0040373 and A0073659 plus
sibling keys stade1710, stenbock1714, and stenbock1713; code 493 shortened from
stenbock1713's probable "dragit" to stem "drag" using this letter's register) to
transcription_letter.txt (237 + 238V + 239H + P.S. 241), verifies byte-for-byte
agreement with decryption_letter.txt, and tallies count_letter.tsv.

Usage:
    python3 targets/bender1712/verify_replay.py
    python3 targets/bender1712/verify_replay.py --write
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

T = Path(__file__).resolve().parent


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_transcription(tr_path: Path, key: dict[str, str]) -> tuple[str, int, int, list[tuple[str, str]]]:
    out_lines = [
        "# Unedited mechanical output of key_bender1712.tsv on transcription_letter.txt",
        "# [n] = unvalued code; <...> = clear text in the manuscript; () = null (<null>)",
    ]
    total_groups = 0
    mapped_groups = 0
    unvalued: list[tuple[str, str]] = []
    for line in tr_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        prefix, body = line.split(":", 1)
        tokens = re.findall(r"<[^>]+>|\S+", body)
        out_toks = []
        for tok in tokens:
            if tok.startswith("<"):
                out_toks.append(tok)
            else:
                total_groups += 1
                clean = tok.replace("?", "")
                if clean in key:
                    mapped_groups += 1
                    val = key[clean]
                    out_toks.append("()" if val == "<null>" else val)
                else:
                    out_toks.append(f"[{clean}]")
                    unvalued.append((prefix, clean))
        out_lines.append(f"{prefix}: " + " ".join(out_toks))
    return "\n".join(out_lines) + "\n", total_groups, mapped_groups, unvalued


def tally_count(count_path: Path) -> tuple[int, int, dict[str, list[int]]]:
    by_part: dict[str, list[int]] = {}
    r_tot = 0
    h_tot = 0
    for line in count_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        part, st = parts[0], parts[2]
        by_part.setdefault(part, [0, 0])
        if st == "R":
            r_tot += 1
            by_part[part][0] += 1
        elif st == "H":
            h_tot += 1
            by_part[part][1] += 1
        else:
            raise ValueError(f"Unexpected status {st!r} in {count_path}")
    return r_tot, r_tot + h_tot, by_part


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_letter.txt before verifying")
    args = ap.parse_args()

    key = load_key(T / "key_bender1712.tsv")
    rendered, tot_g, map_g, unvalued = decode_transcription(T / "transcription_letter.txt", key)
    dec_path = T / "decryption_letter.txt"
    if args.write:
        dec_path.write_text(rendered, encoding="utf-8")

    if not dec_path.exists():
        print(f"FAIL: {dec_path} missing (run with --write)", file=sys.stderr)
        return 1
    actual = dec_path.read_text(encoding="utf-8")
    if actual != rendered:
        print("FAIL: decryption_letter.txt differs from mechanical replay of key_bender1712.tsv", file=sys.stderr)
        return 1

    r_tot, n_tot, by_part = tally_count(T / "count_letter.tsv")
    print(f"Key entries: {len(key)}")
    print(f"Cipher groups mapped: {map_g}/{tot_g} ({100*map_g/tot_g:.2f}%)")
    print(f"Unvalued code occurrences ({len(unvalued)}): {unvalued}")
    for part in ("237", "238V", "239H", "241"):
        rc, hc = by_part[part]
        print(f"  {part}: {rc}/{rc+hc} cipher words read ({hc} holes)")
    print(f"Total cipher words read (Copy 1 strictly): {r_tot}/{n_tot} ({100*r_tot/n_tot:.2f}%), {n_tot - r_tot} holes")
    assert (tot_g, map_g) == (478, 471), f"Unexpected group tally: {map_g}/{tot_g}"
    assert (r_tot, n_tot) == (206, 218), f"Unexpected word tally: {r_tot}/{n_tot}"
    print("OK: mechanical decryption and word ledger verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
