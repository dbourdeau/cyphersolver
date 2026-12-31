#!/usr/bin/env python3
"""Decode the 25 June and 11 July 1863 Buckner-to-Mackall East Tennessee telegrams with MANCHESTERBLUFF.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("235-0067-jun25", "Knoxville, June 25th 1863 — Maj. Gen. S. B. Buckner to Gen. W. W. Mackall, Shelbyville, Tenn. (MS p. 63)"),
    ("235-0089-jul11", "Knoxville, July 11th 1863 — Maj. Gen. S. B. Buckner to Gen. W. W. Mackall, Chattanooga (MS p. 85)"),
]

SKELETONS = {
    "235-0067-jun25": [
        ("clear", "I have at last made out your dispatch. Your wishes shall be complied with. I can"),
        ("cipher_range", 1, 1),
        ("clear", "you"),
        ("cipher_range", 2, 4),
        ("clear", "and nearly"),
        ("cipher_range", 5, 7),
        ("clear", "I will"),
        ("cipher_range", 8, 8),
        ("clear", "them. On your"),
        ("cipher_range", 9, 9),
        ("clear", "I can"),
        ("cipher_range", 10, 10),
        ("clear", "by"),
        ("cipher_range", 11, 12),
    ],
    "235-0089-jul11": [
        ("clear", "I have received instructions to"),
        ("cipher_range", 1, 3),
        ("clear", "for the purpose of a"),
        ("cipher_range", 4, 4),
        ("clear", "To do this"),
        ("cipher_range", 5, 5),
        ("clear", "with"),
        ("cipher_range", 6, 7),
        ("clear", "is essential. Can he"),
        ("cipher_range", 8, 13),
        ("clear", "If desirable I can call to see you."),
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
        f"# Mechanical Vigenere decryption for buckner1863 (keyword: {key}, length {len(key)})",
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
