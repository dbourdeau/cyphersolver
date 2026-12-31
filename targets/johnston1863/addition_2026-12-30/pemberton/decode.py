#!/usr/bin/env python3
"""Decode five February-April 1863 Vicksburg campaign telegrams of Lt. Gen. J. C. Pemberton with MANCHESTERBLUFF.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [('57-0241-gardner', 'Jackson, Feb. 28, 1863 - Lt. Gen. J. C. Pemberton to Maj. Gen. F. Gardner, Port Hudson (Ch. II Vol. 57, MS p. 467)'), ('60-0073a-stevenson', 'Jackson, April 3, 1863 - Lt. Gen. J. C. Pemberton to Maj. Gen. C. L. Stevenson, Vicksburg (Ch. II Vol. 60, MS p. 138)'), ('60-0073b-loring', 'Jackson, April 3, 1863 - Lt. Gen. J. C. Pemberton to Maj. Gen. W. W. Loring, Fort Pemberton via Grenada (Ch. II Vol. 60, MS p. 139)'), ('60-0106-stevenson', 'Jackson, April 11, 1863 - Lt. Gen. J. C. Pemberton to Maj. Gen. C. L. Stevenson, Vicksburg (Ch. II Vol. 60, MS p. 205)'), ('60-0132-johnston', 'Jackson, April 17, 1863 (2:30 A.M.) - Lt. Gen. J. C. Pemberton to Gen. J. E. Johnston, Tullahoma (Ch. II Vol. 60, MS p. 256)')]

SKELETONS = {'57-0241-gardner': [('clear', 'It is reported, but I have no positive information that it was'), ('cipher_range', 1, 1), ('clear', '24- Should you learn certainly that'), ('cipher_range', 2, 2), ('clear', 'send all'), ('cipher_range', 3, 3)], '60-0073a-stevenson': [('cipher_range', 1, 11)], '60-0073b-loring': [('cipher_range', 1, 13)], '60-0106-stevenson': [('clear', 'Take'), ('cipher_range', 1, 2), ('clear', 'from Haynes Bluff. I do not think it safe to take them from Fort Pemberton. I have'), ('cipher_range', 3, 5), ('clear', 'from'), ('cipher_range', 6, 6), ('clear', 'What indications to believe the enemy are preparing for an attack. My information indicates that the enemy is moving up to Memphis.')], '60-0132-johnston': [('clear', 'The following just received from Vicksburg. "Eight (8) Boats passed the Bend one (1) was burnt, two (2) apparently disabled and five (5) gone down (Sgd) C. L. Stevenson" Indications of attack on Vicksburg are so strong,'), ('cipher_range', 1, 11)]}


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
        f"# Mechanical Vigenere decryption for pemberton1863 (keyword: {key}, length {len(key)})",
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
        print(f"PASS: {len(DOCS)} telegrams, {tot_g} cipher groups, {tot_l} cipher letters, keyword {load_key()}")
        return 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print(f"Wrote decryption.txt ({tot_g} groups, {tot_l} letters, keyword {load_key()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
