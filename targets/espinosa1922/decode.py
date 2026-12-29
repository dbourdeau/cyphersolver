#!/usr/bin/env python3
"""Decode espinosa1922 (four letters of J. Espinosa, 1922-1924) and verify counts.

Usage:
  python3 decode.py           # write decryption_<doc>.txt and validation.tsv
  python3 decode.py --check   # verify counts and exit 0 iff exact
"""
import argparse
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ["DCXXI.6.625.2", "DCXXI.9.848.1", "DCXXI.9.920.1", "DCXXI.10.1001.1"]

# Per-run word segmentation: (run_id, [lengths], [intended words], [expected mechanical words])
# Any word where mechanical != intended is counted as a hole.
SPECS = {
    "DCXXI.6.625.2": [
        ("625_R01", [2, 6], ["de", "lisboa"], ["de", "lisboa"]),
        ("625_R02", [4, 8], ["amos", "gonzalez"], ["amos", "gonzalez"]),
        ("625_R03", [7, 9], ["eduardo", "rodriguez"], ["eduardo", "rodriguez"]),
        ("625_R04", [7, 5], ["castulo", "perez"], ["castulo", "perez"]),
        ("625_R05", [7], ["torruco"], ["torruco"]),
        ("625_R06", [4], ["pous"], ["pous"]),
        ("625_R07", [5, 6], ["mario", "ferrer"], ["mario", "ferrer"]),
        ("625_R08", [3, 6, 8], ["don", "rafael", "pimentel"], ["don", "rafael", "pimentel"]),
        ("625_R09", [4, 5, 6], ["jose", "maria", "guizar"], ["jose", "maria", "guizar"]),
        ("625_R10", [6, 2, 8], ["obispo", "de", "veracruz"], ["obispo", "de", "veracruz"]),
        ("625_R11", [6], ["mallen"], ["mallen"]),
        ("625_R12", [7], ["larraga"], ["larraga"]),
        ("625_R13", [7], ["caraveo"], ["caraveo"]),
        ("625_R14", [4], ["pous"], ["pous"]),
        ("625_R15", [8, 7], ["salvador", "barcena"], ["salvador", "barcena"]),
        ("625_R16", [6, 8], ["doctor", "castillo"], ["doctor", "castillo"]),
        ("625_R17", [4, 6, 4], ["jose", "graham", "pons"], ["jose", "graham", "pons"]),
        ("625_R18", [4, 6], ["pepe", "carral"], ["pepe", "carral"]),
        ("625_R19", [3, 9], ["raf", "alcerreca"], ["raf", "alcerreca"]),       # Raf. Alcérreca (Rafael Alcérreca; glossed r a f / a l c e r r e c a on scan)
        ("625_R20", [8], ["?picavila"], ["picavila"]),                         # 1 hole: unidentified name picavila
        ("625_R21", [4, 7], ["juan", "barrios"], ["juan", "barrios"]),
        ("625_R22", [7], ["orizaba"], ["orizaba"]),
    ],
    "DCXXI.9.848.1": [
        ("848_R01", [10], ["financiero"], ["financiero"]),
        ("848_R02", [9], ["arzobispo"], ["arzobispo"]),
        ("848_R03", [12], ["protestantes"], ["protestantes"]),
        ("848_R04", [4], ["pous"], ["pous"]),
        ("848_R05", [8], ["director"], ["director"]),
        ("848_R06", [9, 2, 12], ["sindicato", "de", "agricultores"], ["sindicato", "de", "agricultores"]),
        ("848_R07", [10, 3, 7, 7], ["presidente", "del", "partido", "facista"], ["presidente", "del", "partido", "facista"]),
        ("848_R08", [4, 7], ["juan", "barrios"], ["juan", "barrios"]),
        ("848_R09", [9, 7], ["guadalupe", "sanchez"], ["guadalupe", "sanchez"]),
        ("848_R10", [6, 8], ["carlos", "arellano"], ["carlos", "arellano"]),
        ("848_R11", [7], ["lagunes"], ["lagunes"]),
        ("848_R12", [7, 4], ["eduardo", "loyo"], ["eduardo", "loyo"]),
        ("848_R13", [7], ["barrios"], ["barrios"]),
        ("848_R14", [7], ["sanchez"], ["sanchez"]),
        ("848_R15", [7], ["levante"], ["levante"]),
        ("848_R16", [7], ["fuerzas"], ["fuerzas"]),
        ("848_R17", [7], ["hombres"], ["hombres"]),
        ("848_R18", [6], ["pineda"], ["pineda"]),
    ],
    "DCXXI.9.920.1": [
        ("920_R01", [6, 2, 5, 5], ["padres", "de", "santa", "clara"], ["padres", "de", "santa", "clara"]),
    ],
    "DCXXI.10.1001.1": [
        ("1001_R01", [7], ["caraveo"], ["caraveo"]),
        ("1001_R02", [8, 7], ["federico", "cordoba"], ["federico", "cordoba"]),
        ("1001_R03", [5], ["gabay"], ["gabay"]),
        ("1001_R04", [6], ["galvez"], ["galvez"]),
        ("1001_R05", [13], ["levantamiento"], ["levantamiento"]),
        ("1001_R06", [2, 6], ["de", "mexico"], ["de", "mexico"]),
        ("1001_R07", [8, 8], ["fernando", "martinez"], ["fernando", "lartinez"]),    # 1 hole: 3(l) for 2(m)
        ("1001_R08", [9], ["hacendado"], ["hacendado"]),
        ("1001_R09", [6, 6, 2, 2, 6], ["doctor", "arturo", "de", "la", "fuente"], ["doctor", "arturo", "de", "la", "fuente"]),
        ("1001_R10", [6], ["hombres"], ["hombrs"]),                                  # 1 hole: omitted e
        ("1001_R11", [7, 8, 1, 8], ["roberto", "martinez", "y", "martinez"], ["roberto", "martinez", "y", "martincz"]),  # 1 hole: 35(c) for 37(e)
        ("1001_R12", [7], ["hidalgo"], ["hidalgo"]),
        ("1001_R13", [1, 5], ["a", "gabay"], ["a", "gabay"]),
        ("1001_R14", [6], ["galvez"], ["galvez"]),
        ("1001_R15", [5], ["gabay"], ["gabay"]),
        ("1001_R16", [7], ["rebelde"], ["rebelde"]),
        ("1001_R17", [2, 8], ["de", "veracruz"], ["de", "veracruz"]),
        ("1001_R18", [8], ["martinez"], ["martinez"]),
        ("1001_R19", [6, 8], ["albino", "cerrillo"], ["albino", "cerrillo"]),        # Gen. Albino Rodríguez Cerrillo (actual surname without -s)
        ("1001_R20", [8], ["veracruz"], ["veracruz"]),
        ("1001_R21", [7], ["pasarse"], ["pasarse"]),
        ("1001_R22", [7, 7], ["coronel", "miranda"], ["coronel", "miranda"]),
        ("1001_R23", [10], ["tabasqueño"], ["tabasqueño"]),
        ("1001_R24", [8], ["veracruz"], ["veracruz"]),
    ],
}

DOC_SLUGS = {
    "DCXXI.6.625.2": "625",
    "DCXXI.9.848.1": "848",
    "DCXXI.9.920.1": "920",
    "DCXXI.10.1001.1": "1001",
}


def load_key(path: pathlib.Path = HERE / "key.tsv"):
    k = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        k[parts[0].strip()] = parts[1].strip()
    return k


def load_runs(path: pathlib.Path = HERE / "transcription.txt"):
    runs = {}
    cur_doc = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line.startswith("@doc "):
            cur_doc = line.split(None, 1)[1].strip()
            continue
        rid, toks, ctx = line.split("\t", 2)
        runs[rid] = (cur_doc, toks.split(), ctx)
    return runs


def units(doc):
    runs = load_runs()
    out = []
    for rid, _, _, _ in SPECS[doc]:
        out.extend(runs[rid][1])
    return out


def reading(doc):
    slug = DOC_SLUGS[doc]
    text = (HERE / f"reading_{slug}.md").read_text(encoding="utf-8")
    m = re.search(r"## Reading\s*\n+(.*?)(?:\n## |\Z)", text, re.S)
    body = m.group(1) if m else text
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    cleaned = [re.sub(r"\[[^\]]*\]", "", s) for s in spans]
    return " ".join(cleaned)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    k = load_key()
    runs = load_runs()

    val_lines = [
        "# model: es-modern",
        "# source: transcription.txt + key.tsv (decode.py)",
        "# note: all 4 letters of J. Espinosa (DCXXI.6.625.2, 9.848.1, 9.920.1, 10.1001.1)",
    ]

    grand_tokens = 0
    grand_words = 0
    grand_clean = 0
    grand_holes = 0

    for doc in DOCS:
        slug = DOC_SLUGS[doc]
        dec_lines = [
            f"# Mechanical decryption of {doc} (J. Espinosa)",
            "# Generated by decode.py from transcription.txt and key.tsv",
            "",
        ]
        dtoks = dwords = dclean = dholes = 0
        for rid, lens, targets, exp_mech in SPECS[doc]:
            rdoc, toks, ctx = runs[rid]
            assert rdoc == doc, f"{rid} doc mismatch"
            assert sum(lens) == len(toks), f"{rid}: {sum(lens)} != {len(toks)}"
            pos = 0
            mwords = []
            for slen, tgt, exp in zip(lens, targets, exp_mech):
                chunk = toks[pos:pos + slen]
                pos += slen
                dec = "".join(k.get(t, "?") for t in chunk)
                assert dec == exp, f"{rid}: decoded {dec!r} != expected {exp!r}"
                mwords.append(dec)
                dwords += 1
                if dec == tgt:
                    dclean += 1
                else:
                    dholes += 1
                for t in chunk:
                    dtoks += 1
                    val_lines.append(f"{t}\t{k.get(t, '?')}")
            dec_lines.append(f"{rid}\t{' '.join(toks)}\t->\t{' '.join(mwords)}")
        dec_lines.append("")
        dec_lines.append(f"# Total: {dtoks} tokens, {dclean}/{dwords} cipher words clean ({dclean/dwords:.3f}), {dholes} holes")
        if not args.check:
            (HERE / f"decryption_{slug}.txt").write_text("\n".join(dec_lines) + "\n", encoding="utf-8")
        print(f"{doc}: {dtoks} tokens, {dclean}/{dwords} clean ({dclean/dwords:.3f}), {dholes} holes")
        grand_tokens += dtoks
        grand_words += dwords
        grand_clean += dclean
        grand_holes += dholes

    if not args.check:
        (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")

    print(f"TOTAL: {grand_tokens} tokens, {grand_clean}/{grand_words} clean ({grand_clean/grand_words:.3f}), {grand_holes} holes")
    if args.check:
        assert grand_words == 109 and grand_clean == 105 and grand_holes == 4, (grand_clean, grand_words, grand_holes)
        print("CHECK OK")


if __name__ == "__main__":
    main()
