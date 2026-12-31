#!/usr/bin/env python3
"""Decode five August 1864 Mobile Bay / Meridian crisis telegrams of Maj. Gen. D. H. Maury with COMPLETEVICTORY.

    python3 decode.py            writes decryption.txt
    python3 decode.py --check    rebuilds in memory and compares (exit 1 on diff)
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [('6-0137a-cooper', 'Meridian, Aug. 20, 1864 - Maj. Gen. D. H. Maury to Gen. S. Cooper, Richmond (Ch. II Vol. 6, MS pp. 225-226)'), ('6-0137b-gardner', 'Meridian, Aug. 21, 1864 - Maj. Gen. D. H. Maury to Maj. Gen. F. Gardner, Mobile (Ch. II Vol. 6, MS p. 226)'), ('6-0142a-bragg', 'Meridian, Aug. 28, 1864 - Maj. Gen. D. H. Maury to Gen. B. Bragg, Richmond (Ch. II Vol. 6, MS p. 235)'), ('6-0142b-davis', 'Meridian, Aug. 28, 1864 - Maj. Gen. D. H. Maury to President Jefferson Davis, Richmond (Ch. II Vol. 6, MS p. 236)'), ('6-0143b-forrest', 'Meridian, Aug. 30, 1864 - Maj. Gen. D. H. Maury to Maj. Gen. N. B. Forrest, Grenada (Ch. II Vol. 6, MS p. 238)')]

SKELETONS = {'6-0137a-cooper': [('clear', 'Following just received from Capt Butler, Clinton, La, dated to day "Dispatch from Gen Taylor eighteenth inst states that the'), ('cipher_range', 1, 2), ('clear', 'is'), ('cipher_range', 3, 4), ('clear', 'are'), ('cipher_range', 5, 8), ('clear', 'from Richmond" May I not use'), ('cipher_range', 9, 9), ('clear', 'command as circumstances may indicate?'), ('cipher_range', 10, 11), ('clear', 'and'), ('cipher_range', 12, 12), ('clear', 'require'), ('cipher_range', 13, 13), ('clear', 'immediately.')], '6-0137b-gardner': [('cipher_range', 1, 1), ('clear', 'attacked'), ('cipher_range', 2, 2), ('clear', 'at 5 o clock this morning send me the news, any thing about my family.')], '6-0142a-bragg': [('clear', 'All reported quiet at Mobile. Enemy in N. Miss halted at and near Holly Springs. Raid reported preparing at Vicksburg. Visited Gov. Clark at Macon yesterday. He expects to have 8000 Militia in field in a week. Four thousand already organized. Six thousand small arms & ammunition wanted immediately. Enemy from Clinton gone back to Baton Rouge. Troops from Morganza reported going down river. Capt. Ellis returned. Reports no probability of'), ('cipher_range', 1, 4), ('clear', 'immediately. Louisiana Brigade understood'), ('cipher_range', 5, 9), ('clear', 'Montgomery road reported in running order on 26th.')], '6-0142b-davis': [('clear', 'Went to see Gov. Clark yesterday. He has placed 4000 Troops in Service - is confident of increasing the force to 8000 within a week. These troops help greatly'), ('cipher_range', 1, 6), ('clear', 'which depends mainly on'), ('cipher_range', 7, 15), ('clear', 'Troops reported going down Mississippi from Morganza, probably to Mobile. The Forces at Clinton went back yesterday towards Baton Rouge & Port Hudson.')], '6-0143b-forrest': [('clear', 'Enemy reported moving Troops down from Morganza,'), ('cipher_range', 1, 9), ('clear', 'I will move'), ('cipher_range', 10, 13), ('clear', 'from'), ('cipher_range', 14, 14), ('clear', 'with'), ('cipher_range', 15, 18), ('clear', 'when you'), ('cipher_range', 19, 23), ('clear', 'Six or Seven days might'), ('cipher_range', 24, 28), ('clear', 'I write by Mail.')]}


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
        f"# Mechanical Vigenere decryption for maury1864aug (keyword: {key}, length {len(key)})",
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
