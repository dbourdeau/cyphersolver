#!/usr/bin/env python3
"""Deterministic replay verifier for targets/adolfjohan1657.

Checks:
1. Every cipher token in transcription_elbing_1657.txt (787 tokens) and
   transcription_marienburg_1658.txt (327 tokens) is present in key.tsv.
2. Mechanical decode of every span reproduces decryption_elbing_1657.txt and
   decryption_marienburg_1658.txt byte-for-byte.
3. All 9 previously predicted +37/+28 matrix codes (44, 68, 77, 81, 91, 95,
   97, 98, 108) are directly attested in bare 1657-1658 German plaintext.
"""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[int, str]:
    key: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("code\t") or line.startswith("#"):
            continue
        code, val, *_ = line.split("\t")
        key[int(code)] = val
    return key


def verify_pair(trans_name: str, dec_name: str, key: dict[int, str]) -> tuple[int, int, set[int]]:
    t_rows = [
        line.split("\t")
        for line in (HERE / trans_name).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    d_rows = [
        line.split("\t")
        for line in (HERE / dec_name).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert len(t_rows) == len(d_rows), f"Row count mismatch in {trans_name} vs {dec_name}"

    total = 0
    nulls = 0
    seen: set[int] = set()
    for (sid_t, fol_t, toks_s), (sid_d, fol_d, plain_d, *_rest) in zip(t_rows, d_rows):
        assert sid_t == sid_d and fol_t == fol_d, f"Header mismatch: {sid_t}/{fol_t} vs {sid_d}/{fol_d}"
        toks = [int(x) for x in toks_s.split()]
        out = []
        for t in toks:
            assert t in key, f"Unknown code {t} in {trans_name} {sid_t}"
            seen.add(t)
            total += 1
            if key[t] == "NULL":
                nulls += 1
            else:
                out.append(key[t])
        got = "".join(out)
        assert got == plain_d, f"Decode mismatch in {trans_name} {sid_t}: {got!r} != {plain_d!r}"
    print(f"[PASS] {trans_name}: {len(t_rows)} spans, {total}/{total} tokens (100.00%, {nulls} nulls)")
    return total, nulls, seen


def main() -> None:
    key = load_key(HERE / "key.tsv")
    ta, na, sa = verify_pair("transcription_elbing_1657.txt", "decryption_elbing_1657.txt", key)
    tb, nb, sb = verify_pair("transcription_marienburg_1658.txt", "decryption_marienburg_1658.txt", key)
    seen = sa | sb
    newly_attested = {44: "z", 68: "h", 77: "ö", 81: "z", 91: "c", 95: "b", 97: "o", 98: "u", 108: "i"}
    for c, v in newly_attested.items():
        assert c in seen and key[c] == v, f"Expected attested matrix code {c}={v} missing"
    print(f"[PASS] Total: {ta+tb}/{ta+tb} tokens verified ({na+nb} gap nulls); all 9/9 matrix predictions attested.")


if __name__ == "__main__":
    main()
