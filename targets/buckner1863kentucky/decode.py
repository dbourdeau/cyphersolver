#!/usr/bin/env python3
"""Decode the two 30 August 1863 Buckner-to-Frazer Cumberland Gap telegrams with keyword OURKENTUCKYHOME.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("235-0155-8am", "Loudon, Aug 30 1863, 8 A.M. — Maj. Gen. S. B. Buckner to Brig. Gen. J. W. Frazer, Cumberland Gap (MS p. 150)"),
    ("235-0155-11pm", "Loudon, Aug 30 1863, 11 P.M. — Maj. Gen. S. B. Buckner to Brig. Gen. J. W. Frazer, Cumberland Gap (MS p. 150)"),
]

SKELETONS = {
    "235-0155-8am": [
        ("cipher_range", 1, 3),
        ("clear", "according to my first instructions a week ago."),
    ],
    "235-0155-11pm": [
        ("cipher_range", 1, 3),
        ("clear", "I have sent your despatch to General Bragg and asked his further orders. If you receive nothing further from me by tomorrow afternoon carry out your order of"),
        ("cipher_range", 4, 4),
        ("clear", "The order which you have received was sent also by courier from Abingdon and Jonesboro. Bear this in mind should it be countermanded."),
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
        pt_chars, k_chars = [], []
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
        f"# Mechanical Vigenere decryption for buckner1863kentucky (keyword: {key}, length {len(key)})",
        "# Continuous keystream starting at offset 0 for each telegram; clear prose does not advance the key.",
        "",
    ]
    tot_g, tot_l = 0, 0
    for did, title in DOCS:
        groups = load_groups(did)
        dec = vig_decrypt_groups(groups, key, 0)
        n_l = sum(len(g) for g in groups)
        tot_g += len(groups)
        tot_l += n_l
        lines.append(f"== {did} | {title} ({len(groups)} groups, {n_l} cipher letters)")
        lines.append("CIPHER: " + " ".join(x[0] for x in dec))
        lines.append("KEY   : " + " ".join(x[1] for x in dec))
        lines.append("PLAIN : " + " ".join(x[2] for x in dec))
        parts = []
        for item in SKELETONS[did]:
            if item[0] == "clear":
                parts.append(item[1])
            else:
                a, b = item[1], item[2]
                parts.append(" ".join(dec[i - 1][2] for i in range(a, b + 1)))
        lines.append("TEXT  : " + " ".join(parts))
        lines.append("")
    lines.append(f"# Total: {len(DOCS)} telegrams, {tot_g} cipher groups, {tot_l} cipher letters.")
    return "\n".join(lines) + "\n", tot_g, tot_l


def main():
    txt, tot_g, tot_l = render_decryption()
    out_path = HERE / "decryption.txt"
    if "--check" in sys.argv:
        if not out_path.exists() or out_path.read_text(encoding="utf-8") != txt:
            print("DIFFERS decryption.txt", file=sys.stderr)
            return 1
        print(f"PASS: 2 telegrams, {tot_g} cipher groups, {tot_l} cipher letters, keyword {load_key()}")
        return 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print(f"Wrote decryption.txt ({tot_g} groups, {tot_l} letters, keyword {load_key()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
