"""Verkehrsbuch key for brugge1914: ten-letter words -> figure groups -> Schieber I -> VB numbers.

Run with no arguments to check every row of reading.tsv (exit 1 on any mismatch).

How the telegram was enciphered (recovered 15 Dec 2026):
  1. each VB number (5 digits) gets Schieber I (default slider) on digits 2-4;
  2. the slid group is sent as a ten-letter word: STAMM word for digits 1-3, END word for digits 4-5.
Words 1-3 use setting 376 (key A). Words 4-8 use setting 624 (reserve key A): the switch the telegram itself
orders. Both settings are attested in other 1914 messages (WWI Cipher Repository): 376 on r579-0466 and r1118-0724,
624 on r1213-0246.
"""
import csv
import sys
from pathlib import Path

STRIPS = ("4709263581", "6273508194", "9083465271")   # Schieber I, as in targets/kz2208/deslide.py


def transform(group, key, *, encode=False):
    """Undo (or apply, encode=True) the slider on the middle three digits."""
    if len(group) != 5 or not group.isdigit():
        raise ValueError(f"Expected five digits, got {group!r}")
    out = list(group)
    for pos, (strip, setting) in enumerate(zip(STRIPS, key), start=1):
        offset = strip.index(setting)
        d = group[pos]
        out[pos] = strip[(int(d) + offset) % 10] if encode else str((strip.index(d) - offset) % 10)
    return "".join(out)


# Table entries used. 'attested' = the same Stamm or End word with the same figures on a WWI Cipher Repository page;
# 'gemini' = given in Gemini's report of 15 Dec 2026 and consistent with the crib here, not found attested elsewhere.
STAMM = {
    "CAVEZ": ("222", "gemini"),
    "CEROT": ("226", "attested: CEROTALECO = 22616, nara-rg242-t1022-r0802-0080-vb"),
    "OBVAG": ("592", "attested: OBVAGUMBOG = 592 71, genoa-vb-p008"),
    "IVANN": ("524", "attested: IVANNISCOR = 524 07, genoa-vb-w017"),
    "IGABL": ("490", "attested: IGABLIFUGE = 49095, nara-rg242-t1022-r1118-0724-vb"),
    "INHAB": ("506", "inferred: no attestation; fits the alphabetical gap between attested pages"),
    "ILNIJ": ("499", "attested: ILNIJASANS = 49932, nara-rg242-t1022-r1118-0724-vb"),
    "FIUPP": ("388", "attested: FIUPP + 56 = 38856, nara-rg242-t1022-r1213-0246-vb"),
}
END = {
    "ATHOS": ("36", "attested: ISEUBATHOS = 51636, nara-rg242-t1022-r1118-0724-vb"),
    "ALECO": ("16", "attested: CEROTALECO = 22616; DEASCALECO = 26216, nara-rg242-t1022-r0579-0466-vb"),
    "IFORM": ("94", "attested: HEMIDIFORM = 45994, nara-rg242-t1022-r0579-0466-vb"),
    "ELARD": ("58", "attested: KEGELELARD = 53458, nara-rg242-t1022-r0579-0466-vb"),
    "AXIAL": ("42", "attested: GRIMPAXIAL = 44442, nara-rg242-t1022-r0579-0466-vb"),
    "AJEMB": ("14", "gemini"),
    "IGEMO": ("97", "gemini"),
    "EGOGA": ("56", "attested: EULEFEGOGA = 363 56, genoa-vb-p034"),
}

# Plain VB numbers whose meaning is attested independently of this telegram.
VALUES = {
    "28986": ("32.", "WWI Cipher Repository VB entry"),
    "28846": ("vom Admiralstabe der Marine", "WWI Cipher Repository VB entry"),
    "48402": ("kompromittiert", "WWI Cipher Repository VB entry"),
    "33526": ("bescheinigen", "nara-rg242-t1022-r1213-0246-vb: same cipher group 38856, same setting 624"),
}
NEAR = {
    "57954": "Reserveschlüssel A (inferred: 57955 = 'Reserveschlüssel A sofort in Gebrauch nehmen', tna-adm223-752-19150423-no9-vb)",
    "59828": "Schlüssel A (page 598 = Schlüssel attested; entry not attested)",
    "48767": "tritt sofort in Kraft (page 487 only; entry not attested)",
}


def split_word(word):
    word = word.upper()
    stamm, end = STAMM[word[:5]], END[word[5:]]
    return stamm[0] + end[0]


def rows():
    with Path(__file__).with_name("reading.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check():
    bad = 0
    for r in rows():
        group = split_word(r["tested_word"])
        vb = transform(group, r["setting"])
        ok = group == r["cipher_group"] and vb == r["vb_number"] and transform(vb, r["setting"], encode=True) == group
        if r["vb_number"] in VALUES:
            ok = ok and VALUES[r["vb_number"]][0] == r["vb_value"]
        print(r["index"], r["form_word"], r["tested_word"], group, r["setting"], vb, r["vb_value"], "OK" if ok else "MISMATCH")
        bad += not ok
    print(f"{len(rows()) - bad}/{len(rows())} rows consistent")
    return bad == 0


if __name__ == "__main__":
    sys.exit(0 if check() else 1)
