#!/usr/bin/env python3
"""Decode Maj. Gen. S. B. Buckner's 30 August 1863 and 28 April 1864 telegrams with THENAVYOURPRIDE.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [('235-0154-aug30', 'Loudon, Aug. 30, 1863 - Maj. Gen. S. B. Buckner to Gen. W. W. Mackall, Chattanooga (Ch. II Vol. 235, MS p. 149)'), ('235-0212-apr28', 'Abingdon, April 28, 1864 - Maj. Gen. S. B. Buckner to Maj. Gen. J. C. Breckinridge, Dublin, Va. (Ch. II Vol. 235, MS p. 206)')]

SKELETONS = {'235-0154-aug30': [('clear', 'Shall I'), ('cipher_range', 1, 1), ('clear', 'here or not. Shall I do same with steamers or send them down river to Hiwassee. Assure me of authenticity of the order sending me to the Hiwassee by sending a word or two of your reply to this in cypher.')], '235-0212-apr28': [('clear', 'Maj. Stoddard Johnston knows the key in use last summer, use it on this. I have in the Department about'), ('cipher_range', 1, 1), ('clear', 'Infantry besides Morgans dismounted men'), ('cipher_range', 2, 2), ('clear', 'brigades of Cavalry one of which is in N. C. So that I can assemble at any one point'), ('cipher_range', 3, 3)]}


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
        f"# Mechanical Vigenere decryption for buckner1863navy (keyword: {key}, length {len(key)})",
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
