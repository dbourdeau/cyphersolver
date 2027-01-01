#!/usr/bin/env python3
"""Decode the four March 1865 District of Texas Vigenere telegrams of walker1865 with keyword WEMETBYCHANCE.

    python3 decode.py            writes decryption.txt and prints summary counts
    python3 decode.py --check    rebuilds decryption.txt in memory and checks exact match (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("137-0061-170", "Houston, Mch 11/65 — Maj. Gen. J. G. Walker to Gen. E. Kirby Smith, Shreveport (#170, MS p. 116)"),
    ("137-0062-174", "Houston, Mch 14/65 — Maj. Gen. J. G. Walker to Brig. Gen. W. R. Boggs (#174, MS p. 118)"),
    ("137-0062-175", "Houston, Mch 14th 1865 — Maj. Gen. J. G. Walker to Brig. Gen. W. R. Boggs, Shreveport (#175, MS p. 118)"),
    ("137-0062-177", "Houston, Mch 15th 1865 — Maj. Gen. J. G. Walker to Brig. Gen. Boggs, Shreveport (#177, MS p. 119)"),
]

# Full document skeletons: ("clear", text) or ("cipher", group_index_1based)
SKELETONS = {
    "137-0061-170": [
        ("clear", "Cypher dispatches received. On account of the swollen condition of the streams I recommend that"),
        ("cipher_range", 1, 12),
        ("clear", "to which point the"),
        ("cipher_range", 13, 15),
        ("clear", "are navigable for Steamers"),
        ("cipher_range", 16, 17),
        ("clear", "is ten miles from"),
        ("cipher_range", 18, 18),
        ("clear", "and the latter seventy miles to"),
        ("cipher_range", 19, 19),
        ("clear", "I have a corn depot at"),
        ("cipher_range", 20, 20),
        ("clear", "and can send other supplies by"),
        ("cipher_range", 21, 21),
        ("clear", "If that route is decided upon, the troops could not reach"),
        ("cipher_range", 22, 22),
        ("clear", "by the route proposed in six weeks."),
    ],
    "137-0062-174": [
        ("clear", "Will"),
        ("cipher_range", 1, 2),
        ("clear", "come by"),
        ("cipher_range", 3, 5),
    ],
    "137-0062-175": [
        ("clear", "Your cypher dispatch of to-day received. If the two steamers now up the Sabine, with stores for Shreveport, return to Beaumont in time, I can"),
        ("cipher_range", 1, 8),
        ("clear", "If not the steamboats I have left will not be sufficient for more than"),
        ("cipher_range", 9, 17),
    ],
    "137-0062-177": [
        ("clear", "General Robertson reports"),
        ("cipher_range", 1, 4),
        ("clear", "in camps, of which eight hundred and fifty are on duty at Dallas and Tyler."),
    ],
}


def load_key():
    rows = list(csv.DictReader((HERE / "key.tsv").open(encoding="utf-8"), delimiter="\t"))
    rows.sort(key=lambda r: int(r["position"]))
    return "".join(r["key_letter"].strip().upper() for r in rows)


def load_groups(doc_id):
    p = HERE / "transcription" / f"{doc_id}.txt"
    groups = []
    for raw in p.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        groups.extend(s.split())
    return groups


def vig_decrypt_groups(groups, key, offset=0):
    klen = len(key)
    idx = offset
    out = []
    for g in groups:
        pt_chars = []
        k_chars = []
        for ch in g:
            if ch.isalpha():
                ci = ord(ch.upper()) - 65
                ki = ord(key[idx % klen]) - 65
                pt_chars.append(chr((ci - ki) % 26 + 65))
                k_chars.append(key[idx % klen])
                idx += 1
        out.append((g, "".join(k_chars), "".join(pt_chars)))
    return out


def render_decryption():
    key = load_key()
    lines = [
        f"# Mechanical Vigenere decryption for walker1865 (keyword: {key}, length {len(key)})",
        "# Continuous keystream starting at offset 0 for each telegram; clear prose does not advance the key.",
        "",
    ]
    tot_letters = 0
    tot_groups = 0
    for did, title in DOCS:
        groups = load_groups(did)
        dec = vig_decrypt_groups(groups, key, 0)
        n_let = sum(len(g) for g in groups)
        tot_letters += n_let
        tot_groups += len(groups)
        lines.append(f"== {did} | {title} ({len(groups)} groups, {n_let} cipher letters)")
        lines.append("CIPHER: " + " ".join(x[0] for x in dec))
        lines.append("KEY   : " + " ".join(x[1] for x in dec))
        lines.append("PLAIN : " + " ".join(x[2] for x in dec))
        # Assembled interspersed line
        parts = []
        for item in SKELETONS[did]:
            if item[0] == "clear":
                parts.append(item[1])
            else:
                a, b = item[1], item[2]
                parts.append(" ".join(dec[i - 1][2] for i in range(a, b + 1)))
        lines.append("TEXT  : " + " ".join(parts))
        lines.append("")
    lines.append(f"# Total: {len(DOCS)} telegrams, {tot_groups} cipher groups, {tot_letters} cipher letters.")
    return "\n".join(lines) + "\n", tot_groups, tot_letters


def main():
    txt, tot_groups, tot_letters = render_decryption()
    out_path = HERE / "decryption.txt"
    if "--check" in sys.argv:
        if not out_path.exists():
            print("MISSING decryption.txt", file=sys.stderr)
            return 1
        cur = out_path.read_text(encoding="utf-8")
        if cur != txt:
            print("DIFFERS decryption.txt", file=sys.stderr)
            return 1
        print(f"PASS: 4 telegrams, {tot_groups} cipher groups, {tot_letters} cipher letters, keyword {load_key()}")
        return 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print(f"Wrote decryption.txt ({tot_groups} groups, {tot_letters} letters, keyword {load_key()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
