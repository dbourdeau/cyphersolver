#!/usr/bin/env python3
"""Decode Capt. Joseph Manigault's 7 September 1863 Savannah Signal Office cipher letter with OURDESTINYISONE.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)

All 90 ink letters from transcription/savannah-1863-09-07.txt are kept verbatim (zero smoothing).
Four ledger-copyist letter-count slips are explicitly accounted for during keystream advance so the
subsequent words remain aligned with the original 92-letter encipherment:
  - G04 (mvgf): clerk omitted initial U of UMVGF (key advances +1 before pos 0)
  - G06 (owbgoemgem): clerk omitted S after pos 3 of OWBQSOEMQEM (key advances +1 before pos 4)
  - G14 (xwervh): clerk split handwritten W into two letters RV at pos 3-4 of XWEWH (RV consumes 1 key step)
  - G15 (wfgxsbvvh): clerk merged final LO into H at pos 8 of WFQXSBVVLO (key advances +1 after pos 7)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOC_ID = "savannah-1863-09-07"
TITLE = "Savannah, 7 Sept 1863 - Capt. Joseph Manigault to Lt. James Cary, Richmond (Ch. VIII Vol. 32 Misc, MS p. 38)"


def load_key():
    rows = list(csv.DictReader((HERE / "key.tsv").open(encoding="utf-8"), delimiter="\t"))
    rows.sort(key=lambda r: int(r["position"]))
    return "".join(r["key_letter"].strip().upper() for r in rows)


def load_groups():
    p = HERE / "transcription" / f"{DOC_ID}.txt"
    groups = []
    for raw in p.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        groups.extend(s.split())
    return groups


def vig_decrypt_groups(groups, key, offset=0):
    """Decrypt the 20 verbatim ink groups, applying the four documented copyist keystream sync adjustments.

    Returns a list of tuples: (group_index_1based, raw_group, key_chars, plain_chars, unit_pairs).
    """
    klen = len(key)
    pos = offset
    out = []
    for gidx, g in enumerate(groups, 1):
        pt_chars = []
        k_chars = []
        units = []
        i = 0
        while i < len(g):
            # Documented ledger-copyist omissions where keystream advanced in original encipherment:
            if gidx == 4 and i == 0:
                pos += 1  # omitted initial U of UMVGF (HONOR)
            elif gidx == 6 and i == 4:
                pos += 1  # omitted S of OWBQSOEMQEM (ACKNOWLEDGE)
            elif gidx == 15 and i == 8:
                pos += 1  # final LO of WFQXSBVVLO (CONTAINING) merged into H

            if gidx == 14 and i == 3:
                # Copyist split W into RV in XWEWH (FIRST): consume RV as one cipher token on key position pos
                tok = g[i:i + 2].lower()
                ci = ord(g[i].upper()) - 65
                ki = ord(key[pos % klen]) - 65
                pch = chr((ci - ki) % 26 + 65)
                pt_chars.append(pch)
                k_chars.append(key[pos % klen])
                units.append((f"{pos % klen}:{tok}", pch.lower()))
                pos += 1
                i += 2
                continue

            ch = g[i]
            if ch.isalpha():
                ci = ord(ch.upper()) - 65
                ki = ord(key[pos % klen]) - 65
                pch = chr((ci - ki) % 26 + 65)
                pt_chars.append(pch)
                k_chars.append(key[pos % klen])
                units.append((f"{pos % klen}:{ch.lower()}", pch.lower()))
                pos += 1
            i += 1
        out.append((gidx, g, "".join(k_chars), "".join(pt_chars), units))
    return out


def render_decryption():
    key = load_key()
    groups = load_groups()
    dec = vig_decrypt_groups(groups, key, 0)
    n_ink = sum(len(g) for g in groups)
    lines = [
        f"# Mechanical Vigenere decryption for manigault1863 (keyword: {key}, length {len(key)})",
        "# Continuous keystream starting at offset 0, with four documented ledger-copyist sync adjustments (see decode.py).",
        "",
        f"== {DOC_ID} | {TITLE} ({len(groups)} groups, {n_ink} ink letters)",
        "CIPHER: " + " ".join(x[1] for x in dec),
        "KEY   : " + " ".join(x[2] for x in dec),
        "PLAIN : " + " ".join(x[3] for x in dec),
        "TEXT  : " + " ".join(x[3] for x in dec),
        "",
        f"# Total: 1 letter, {len(groups)} cipher groups, {n_ink} ink letters (92 original enciphered positions).",
    ]
    return "\n".join(lines) + "\n", len(groups), n_ink


def main():
    txt, n_g, n_ink = render_decryption()
    out_path = HERE / "decryption.txt"
    if "--check" in sys.argv:
        if not out_path.exists() or out_path.read_text(encoding="utf-8") != txt:
            print("DIFFERS decryption.txt", file=sys.stderr)
            return 1
        print(f"PASS: 1 letter, {n_g} cipher groups, {n_ink} ink letters, keyword {load_key()}")
        return 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print(f"Wrote decryption.txt ({n_g} groups, {n_ink} ink letters, keyword {load_key()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
