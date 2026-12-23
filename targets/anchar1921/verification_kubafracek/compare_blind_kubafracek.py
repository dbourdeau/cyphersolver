"""Blind comparison of Jakub Frackiewicz's CAW-WBH transcription of ARAP177
against targets/anchar1921/texts/ARAP177/{witness.txt,cipher.txt,collated.txt}.

Stdlib-only. Reuses the repo's transposition order and key.tsv directly.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND = HERE / "blind_transcription.txt"
EXPECTED_LF_SHA256 = "6647c8de05132c7c765060f66ff7496ce793526c4ae64d39da185d3533bbff16"


def load_fields(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    raw = " ".join(s for s in lines if not s.startswith("#")).split()
    assert len(raw) == 87, f"Expected 87 fields in {path}, got {len(raw)}"
    return raw


def parse_blind(path: Path) -> tuple[list[str], list[str]]:
    """Return (body_tokens_without_counters, running_counters)."""
    tokens: list[str] = []
    counters: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^L([1-8]):\s*(.+)$", line)
        if not m:
            continue
        for tok in m.group(2).split():
            if tok in ("00025", "00050", "00075"):
                counters.append(tok)
            else:
                tokens.append(tok)
    return tokens, counters


def best_digits_with_doubt_positions(tok: str) -> tuple[str, set[int]]:
    """Convert e.g. '398?69' -> ('39869', {2}), '53219?' -> ('53219', {4})."""
    out = []
    doubts = set()
    for ch in tok:
        if ch == "?":
            if out:
                doubts.add(len(out) - 1)
        else:
            out.append(ch)
    return "".join(out), doubts


def to_5digit_mask(tok: str, g_idx: int) -> tuple[str, str]:
    """Return (blind_best_5, blind_masked_5) for replay comparison."""
    # Strip trailing punctuation used as telegraph separator
    clean_raw = tok.rstrip(":.,")
    if tok == "eegff":
        return "?????", "?????"
    if tok == "-?-":
        return "?????", "?????"
    if tok == "375236":  # 6 digits on tape (witness masks 2nd as 3?236; keep witness shape for alignment)
        return "3?236", "3?236"
    if tok == "161302":  # 6 digits on tape (witness masks all 5)
        return "?????", "?????"
    if tok == "1249:56":  # 6 digits + colon on tape (witness masks all 5)
        return "?????", "?????"

    best, doubts = best_digits_with_doubt_positions(tok)
    # Remove non-digit marks (leading/trailing dots, colons)
    if tok.startswith(".") and len(tok) == 5:
        s = "?" + tok[1:]
        return s, s
    if tok == "23.54":
        return "23?54", "23?54"
    if tok == "62.2.":
        return "62?2?", "62?2?"
    if tok == "9...0.":
        return "9??0?", "9??0?"
    if tok == "113...":
        return "113??", "113??"
    if tok == "7260..":
        return "7260?", "7260?"
    if tok == "8424.":
        return "8424?", "8424?"
    # Strip trailing colon/dot on normal 5-digit groups
    stripped = best.rstrip(":.,")
    if re.fullmatch(r"[0-9]{5}", stripped):
        masked = "".join("?" if i in doubts else ch for i, ch in enumerate(stripped))
        return stripped, masked
    raise ValueError(f"Unhandled token at g{g_idx}: {tok!r}")


def payload(g: list[str]) -> list[tuple[int, int]]:
    return [
        (i, j)
        for i in range(1, len(g))
        if i not in (len(g) - 3, len(g) - 2)
        for j in range(5)
        if i > 10 or j != 2
    ]


def decode(groups: list[str], order: list[int], n: int) -> list[tuple[str, str, str]]:
    slots = payload(groups)
    route = [i for col in order for i in range(col, n, len(order))]
    row: list[tuple[str, str] | None] = [None] * n
    for pos, (i, j) in zip(route, slots[:n], strict=True):
        row[pos] = (groups[i][j], f"{i+1}.{j+1}")
    pairs = []
    for k in range(0, n, 2):
        (a, x), (b, y) = row[k], row[k + 1]  # type: ignore[misc]
        pairs.append((a + b, x, y))
    return pairs


def load_key(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return {r["pair"]: r["extended"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}


def main() -> None:
    raw = BLIND.read_bytes()
    has_cr = b"\r" in raw
    lf_sha = hashlib.sha256(raw).hexdigest()
    print(f"blind_transcription.txt bytes: {len(raw)}, has CR: {has_cr}")
    print(f"LF SHA-256: {lf_sha}")
    assert not has_cr, "CR found in blind_transcription.txt!"
    assert lf_sha == EXPECTED_LF_SHA256, f"SHA mismatch: {lf_sha} != {EXPECTED_LF_SHA256}"
    print("SHA-256 check: OK\n")

    witness = load_fields(TARGET / "texts" / "ARAP177" / "witness.txt")
    primary = load_fields(TARGET / "texts" / "ARAP177" / "collated.txt")
    wires = json.loads((TARGET / "wires.json").read_text(encoding="utf-8"))
    w = wires["ARAP177"]
    key = load_key(TARGET / "key.tsv")

    blind_body, counters = parse_blind(BLIND)
    print(f"Parsed blind body tokens (excl. counters): {len(blind_body)}")
    print(f"Running counters observed: {counters}")
    # The Polish reception lacks the first 3 fields (g01-g03).
    assert len(blind_body) == 84, f"Expected 84 surviving groups, got {len(blind_body)}"
    blind_raw_87 = ["?????"] * 3 + blind_body

    # Convert blind raw tokens to aligned 5-char strings (best and doubt-masked)
    blind_best_87 = ["?????"] * 3
    blind_mask_87 = ["?????"] * 3
    for g_idx in range(4, 88):
        b, m = to_5digit_mask(blind_raw_87[g_idx - 1], g_idx)
        blind_best_87.append(b)
        blind_mask_87.append(m)

    # Compare surviving 84 groups (g04..g87) vs witness.txt and primary collated.txt
    w_exact_best = 0
    w_exact_mask = 0
    w_dig_total = 0
    w_dig_both_known = 0
    w_dig_match_known = 0
    w_dig_blind_extra_known = 0
    w_dig_witness_extra_known = 0

    mismatches = []
    for g_idx in range(4, 88):
        raw_tok = blind_raw_87[g_idx - 1]
        bb = blind_best_87[g_idx - 1]
        bm = blind_mask_87[g_idx - 1]
        wt = witness[g_idx - 1]
        pr = primary[g_idx - 1]
        if bb == wt:
            w_exact_best += 1
        if bm == wt:
            w_exact_mask += 1
        if bb != wt or bm != wt or "?" in raw_tok:
            mismatches.append((g_idx, raw_tok, bb, bm, wt, pr))
        for d_idx in range(5):
            w_dig_total += 1
            bc, wc = bb[d_idx], wt[d_idx]
            if bc != "?" and wc != "?":
                w_dig_both_known += 1
                if bc == wc:
                    w_dig_match_known += 1
            elif bc != "?" and wc == "?":
                w_dig_blind_extra_known += 1
            elif bc == "?" and wc != "?":
                w_dig_witness_extra_known += 1

    print("\n=== BLIND vs witness.txt (CAW-WBH, g04..g87 = 84 groups / 420 digit slots) ===")
    print(f"Group exact match (best-reading digits): {w_exact_best}/84 ({100*w_exact_best/84:.2f}%)")
    print(f"Group exact match (doubts masked as ?):  {w_exact_mask}/84 ({100*w_exact_mask/84:.2f}%)")
    print(f"Digit exact match (both known):          {w_dig_match_known}/{w_dig_both_known} ({100*w_dig_match_known/w_dig_both_known:.2f}%)")
    print(f"Digit slots where blind read & witness masked: {w_dig_blind_extra_known}")
    print(f"Digit slots where witness read & blind masked: {w_dig_witness_extra_known}")

    # Blind vs NARA primary (collated.txt)
    p_dig_both_known = 0
    p_dig_match_known = 0
    p_grp_exact = 0
    for g_idx in range(4, 88):
        bb = blind_best_87[g_idx - 1]
        pr = primary[g_idx - 1]
        if bb == pr:
            p_grp_exact += 1
        for bc, pc in zip(bb, pr):
            if bc != "?" and pc != "?":
                p_dig_both_known += 1
                if bc == pc:
                    p_dig_match_known += 1
    print("\n=== BLIND vs collated.txt (NARA M316-042-0952, g04..g87 = 84 groups) ===")
    print(f"Group exact match (best-reading digits): {p_grp_exact}/84 ({100*p_grp_exact/84:.2f}%)")
    print(f"Digit exact match (both known):          {p_dig_match_known}/{p_dig_both_known} ({100*p_dig_match_known/p_dig_both_known:.2f}%)")

    # Complete mismatch / doubt table
    print("\n=== COMPLETE DIFF & DOUBT TABLE (g04..g87) ===")
    print(f"{'grp':>4} {'blind_raw':<10} {'blind_best':<10} {'witness':<8} {'NARA':<8} {'note'}")
    for g_idx, raw_tok, bb, bm, wt, pr in mismatches:
        notes = []
        if bb != wt:
            diffs = [f"d{j+1}:{bb[j]}!={wt[j]}" for j in range(5) if bb[j] != wt[j]]
            notes.append(",".join(diffs))
        if "?" in raw_tok:
            notes.append("blind_doubt(?)")
        if bb != pr:
            pdiffs = [f"d{j+1}:{bb[j]}/{pr[j]}" for j in range(5) if bb[j] != pr[j] and bb[j] != "?" and pr[j] != "?"]
            if pdiffs:
                notes.append("vsNARA(" + ",".join(pdiffs) + ")")
        if wt != pr and any(wt[j] != "?" and pr[j] != "?" and wt[j] != pr[j] for j in range(5)):
            notes.append("witness!=NARA")
        print(f"g{g_idx:02d}  {raw_tok:<10} {bb:<10} {wt:<8} {pr:<8} {' | '.join(notes)}")

    # Replay decoder on all three aligned 87-group streams
    order = w["order"]
    n = w["digits"]
    pairs_w = decode(witness, order, n)
    pairs_b = decode(blind_best_87, order, n)
    pairs_p = decode(primary, order, n)

    print("\n=== DECODE REPLAY (order width 22, 205 pairs, key.tsv extended 96-entry table) ===")
    lit_w = "".join(key.get(a, "?") for a, _, _ in pairs_w)
    lit_b = "".join(key.get(a, "?") for a, _, _ in pairs_b)
    lit_p = "".join(key.get(a, "?") for a, _, _ in pairs_p)
    print(f"Repo witness vs NARA exact numeric pairs: {sum(a == c and a.isdigit() for (a,_,_), (c,_,_) in zip(pairs_w, pairs_p))}/205")
    print(f"Blind best   vs NARA exact numeric pairs: {sum(b == c and b.isdigit() for (b,_,_), (c,_,_) in zip(pairs_b, pairs_p))}/205")
    print(f"Blind best   vs repo witness exact pairs: {sum(b == a for (b,_,_), (a,_,_) in zip(pairs_b, pairs_w))}/205")
    print(f"Blind best   vs repo witness exact vals:  {sum(key.get(b,'?') == key.get(a,'?') for (b,_,_), (a,_,_) in zip(pairs_b, pairs_w))}/205")

    print("\n=== PAIR-LEVEL DIFFS: blind_best vs repo witness ===")
    print(f"{'pair':>4} {'coords':<13} {'blind':<6} {'b_val':<6} {'wit':<6} {'w_val':<6} {'NARA':<6} {'n_val':<6}")
    for i, ((b, lx, ly), (a, _, _), (c, _, _)) in enumerate(zip(pairs_b, pairs_w, pairs_p), 1):
        if b != a:
            print(f"{i:4d} {lx},{ly:<7} {b:<6} {key.get(b,'?'):<6} {a:<6} {key.get(a,'?'):<6} {c:<6} {key.get(c,'?'):<6}")

    # Quick check: digit-conflict sites vs NARA (where witness != NARA and blind != witness, or blind read masked digit)
    print("\n=== WITNESS vs NARA: ALL GROUP DIFFERENCES ON SURVIVING 84 GROUPS ===")
    n_diff_grps = 0
    for g_idx in range(4, 88):
        wt, pr = witness[g_idx - 1], primary[g_idx - 1]
        if any(wt[j] != "?" and pr[j] != "?" and wt[j] != pr[j] for j in range(5)):
            n_diff_grps += 1
    print(f"Groups where known witness digits differ from NARA primary: {n_diff_grps}/84")

    print("\nRepo witness literal:", lit_w)
    print("Blind best   literal:", lit_b)
    print("NARA primary literal:", lit_p)


if __name__ == "__main__":
    main()
