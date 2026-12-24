#!/usr/bin/env python3
"""Apply the reconstructed 1914-1916 Portuguese MNE Berlin codebook table
(codes_816.tsv + separate bridged_ahpr1918.tsv) to Cyphersolver catalogue
entries #7440-#7449, count verbatim decoded groups, and run the leave-one-out
holdout test on PT/MPR/ASP control id=133186 p. 1.

Usage:
    python targets/pais1915/apply_table.py
    python targets/pais1915/apply_table.py --print-decoded

Licence: CC BY 4.0 (joaocpst-code / Antigravity Gemini Neon)
"""

import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_primary_table(path: Path):
    """Return dict: group -> (word, set_of_controls, page)."""
    table = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            ctrls = {c.strip() for c in row["controls"].split(",") if c.strip()}
            table[row["group"]] = (row["word"], ctrls, row["page"])
    return table


def load_bridged_table(path: Path):
    """Return dict: group -> (word, page_1915, page_1918, anchor_matches)."""
    table = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            table[row["group"]] = (
                row["word"],
                row["page_1915"],
                row["page_1918_ahpr"],
                row["anchor_matches"],
            )
    return table


def load_tokens(path: Path):
    """Read non-comment whitespace-separated tokens from a ciphertext file."""
    toks = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        toks.extend(line.split())
    return toks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--print-decoded", action="store_true", help="Print decoded token streams for #7440-#7449")
    args = ap.parse_args()

    primary = load_primary_table(HERE / "codes_816.tsv")
    bridged = load_bridged_table(HERE / "bridged_ahpr1918.tsv")

    assert len(primary) == 816, f"Expected 816 primary codes, got {len(primary)}"
    assert len(bridged) == 15, f"Expected 15 bridged codes, got {len(bridged)}"
    assert not (set(primary) & set(bridged)), "Overlap between primary and bridged tables"

    # 1. Verify 4 exact linear calendar laws in primary table
    assert primary["10431"][0] == "8 de Janeiro"
    assert primary["21431"][0] == "19 de Janeiro"
    assert primary["24431"][0] == "22 de Janeiro"
    assert primary["47500"][0] == "7 de Fevereiro"
    assert primary["63500"][0] == "23 de Fevereiro"
    assert primary["66500"][0] == "26 de Fevereiro"
    assert primary["68500"][0] == "28 de Fevereiro"
    assert primary["88853"][0] == "3 de Março"
    assert primary["91853"][0] == "6 de Março"
    assert primary["10783"][0] == "25 de Março"

    # 2. Apply table across all 10 catalogue entries (#7440-#7449)
    expected_counts = {
        "7440": (108, 56),
        "7441": (15, 7),
        "7442": (24, 12),
        "7443": (6, 2),
        "7444": (76, 49),
        "7445": (105, 66),
        "7446": (225, 87),  # Letter No. 72 (41/110) + Telegram No. 52 (46/115)
        "7447": (244, 127),
        "7448": (109, 38),
        "7449": (39, 20),
    }

    tot_n = tot_dec = tot_pri = tot_bri = tot_num = 0
    print("=== CYPHERSOLVER #7440-#7449 VERBATIM DECODING COUNTS ===")
    for cid, (exp_n, exp_d) in expected_counts.items():
        toks = load_tokens(HERE / "ciphertexts" / f"{cid}.txt")
        n_pri = n_bri = n_num = 0
        out_words = []
        for t in toks:
            if t in primary:
                n_pri += 1
                out_words.append(primary[t][0])
            elif t in bridged:
                n_bri += 1
                out_words.append(f"*{bridged[t][0]}*")
            elif t.isdigit() and len(t) <= 3:
                n_num += 1
                out_words.append(t)
            else:
                out_words.append(f"[{t}]")
        n_dec = n_pri + n_bri + n_num
        assert (len(toks), n_dec) == (exp_n, exp_d), (cid, len(toks), n_dec, exp_n, exp_d)
        tot_n += len(toks)
        tot_dec += n_dec
        tot_pri += n_pri
        tot_bri += n_bri
        tot_num += n_num
        print(
            f"  #{cid}: {n_dec:3d}/{len(toks):3d} ({100*n_dec/len(toks):5.1f}%) "
            f"[direct={n_pri}, bridged={n_bri}, numerals={n_num}]"
        )
        if args.print_decoded:
            print("    " + " ".join(out_words))

    assert (tot_n, tot_dec) == (951, 464), (tot_n, tot_dec)
    print(
        f"TOTAL (#7440-#7449): {tot_dec}/{tot_n} ({100*tot_dec/tot_n:.1f}%) "
        f"[direct={tot_pri}, bridged={tot_bri}, numerals={tot_num}, unread={tot_n-tot_dec}]"
    )

    # 3. Leave-one-out holdout test on PT/MPR/ASP control id=133186 p. 1
    t186 = load_tokens(HERE / "controls" / "133186_p1.txt")
    assert len(t186) == 172, f"Expected 172 tokens on 133186 p. 1, got {len(t186)}"
    # Exclude every code whose only control is 133186
    holdout_table = {
        g: v[0]
        for g, v in primary.items()
        if any(src != "133186" for src in v[1])
    }
    matched_toks = [t for t in t186 if t in holdout_table]
    matched_uniq = sorted(set(matched_toks))
    assert len(matched_toks) == 96, f"Expected 96/172 holdout matches, got {len(matched_toks)}"
    assert len(matched_uniq) == 70, f"Expected 70 distinct holdout codes, got {len(matched_uniq)}"
    # Verify complete control attribution: all 70 distinct holdout codes name 133186 in codes_816.tsv
    missing_186 = [g for g in matched_uniq if "133186" not in primary[g][1]]
    assert not missing_186, f"Codes in 133186 p. 1 missing '133186' in controls column: {missing_186}"

    print("\n=== LEAVE-ONE-OUT HOLDOUT TEST (MPR CONTROL id=133186 p. 1) ===")
    print(
        f"  Matched using other 21 controls only: {len(matched_toks)}/{len(t186)} "
        f"({100*len(matched_toks)/len(t186):.1f}%), {len(matched_uniq)} distinct codes"
    )
    print(
        f"  Control attribution audit           : {len(matched_uniq)}/{len(matched_uniq)} "
        f"distinct holdout codes list '133186' in codes_816.tsv"
    )
    print("\nALL CHECKS PASSED — EXIT CODE 0")


if __name__ == "__main__":
    main()
