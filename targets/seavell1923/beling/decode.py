#!/usr/bin/env python3
"""Decode seavell1923/beling (DCXXI.4.380.1 and DCXXI.10.969.1) and verify counts."""
import argparse
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ["DCXXI.4.380.1", "DCXXI.10.969.1"]

SEGMENTS = {
    ("DCXXI.4.380.1", "R01"): ([9], ["movimiento"]),
    ("DCXXI.4.380.1", "R02"): ([9], ["arzobispo"]),
    ("DCXXI.4.380.1", "R03"): ([2, 2, 3], ["de", "la", "hoz"]),
    ("DCXXI.4.380.1", "R04"): ([13], ["nombramientos"]),
    ("DCXXI.4.380.1", "R05"): ([5], ["ariza"]),
    ("DCXXI.4.380.1", "R06"): ([2, 2, 3], ["de", "la", "hoz"]),
    ("DCXXI.4.380.1", "R07"): ([7], ["escobar"]),
    ("DCXXI.4.380.1", "R08"): ([7], ["escobar"]),
    ("DCXXI.4.380.1", "R09"): ([9], ["militares"]),
    ("DCXXI.4.380.1", "R10"): ([7, 7], ["primera", "reserva"]),
    ("DCXXI.4.380.1", "R11"): ([7], ["ojitlan"]),
    ("DCXXI.4.380.1", "R12"): ([7, 9], ["capitan", "dominguez"]),
    ("DCXXI.4.380.1", "R13"): ([7, 5], ["general", "palma"]),
    ("DCXXI.4.380.1", "R14"): ([7], ["subleve"]),
    ("DCXXI.4.380.1", "R15"): ([10], ["guarnicion"]),
    ("DCXXI.4.380.1", "R16"): ([9], ["sacerdote"]),
    ("DCXXI.4.380.1", "R17"): ([10], ["villalobos"]),
    ("DCXXI.4.380.1", "R18"): ([6], ["oaxaca"]),
    ("DCXXI.4.380.1", "R19"): ([5], ["opero"]),
    ("DCXXI.4.380.1", "R20"): ([4, 6], ["ines", "davila"]),
    ("DCXXI.4.380.1", "R21"): ([7, 5, 6], ["general", "mario", "ferrer"]),
    ("DCXXI.4.380.1", "R22"): ([4], ["jefe"]),
    ("DCXXI.4.380.1", "R23"): ([11], ["operaciones"]),
    ("DCXXI.4.380.1", "R24"): ([6], ["oaxaca"]),
    ("DCXXI.4.380.1", "R25"): ([9, 10], ["elementos", "felicistas"]),
    ("DCXXI.4.380.1", "R26"): ([7], ["general"]),
    ("DCXXI.4.380.1", "R27"): ([7], ["general"]),
    ("DCXXI.4.380.1", "R28"): ([7, 6, 6], ["general", "felipe", "chacon"]),
    ("DCXXI.4.380.1", "R29"): ([5], ["espia"]),
    ("DCXXI.10.969.1", "R01"): ([8, 8, 1, 7], ["fernando", "pimentel", "y", "fagoaga"]),
    ("DCXXI.10.969.1", "R02"): ([8], ["fernando"]),
    ("DCXXI.10.969.1", "R03"): ([6], ["orozco"]),
    ("DCXXI.10.969.1", "R04"): ([8], ["pimentel"]),
}


def load_key(path: pathlib.Path = HERE / "key.tsv"):
    k = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        k[p[0].strip()] = p[1].strip()
    return k


def load_runs(doc_filter=None):
    runs = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        doc, rid, toks, ctx = line.split("\t", 3)
        if doc_filter and doc != doc_filter:
            continue
        groups = [t for t in toks.split() if t != "|"]
        runs.append((doc, rid, groups, ctx))
    return runs


def key(doc=None):
    return load_key()


def units(doc=None):
    out = []
    for _, _, groups, _ in load_runs(doc):
        out.extend(groups)
    return out


def reading(doc=None):
    docs = [doc] if doc else DOCS
    spans = []
    for d in docs:
        txt = (HERE / "texts" / f"{d}_reading.md").read_text(encoding="utf-8")
        m = re.search(r"## Reading\s*\n+(.*?)(?:\n## |\Z)", txt, re.S)
        body = m.group(1) if m else txt
        spans.extend(re.findall(r"⟦([^⟧]+)⟧", body))
    return " ".join(spans)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    k = load_key()
    all_runs = load_runs()
    val_lines = [
        "# model: es-modern",
        "# source: transcription.txt + key.tsv (decode.py)",
    ]
    tot_w = tot_c = tot_tok = 0
    for d in DOCS:
        d_runs = [r for r in all_runs if r[0] == d]
        d_lines = [f"# Mechanical decryption of {d}", ""]
        dw = dc = dt = 0
        for _, rid, groups, _ in d_runs:
            lens, exps = SEGMENTS[(d, rid)]
            assert sum(lens) == len(groups), f"{d} {rid}: {sum(lens)} != {len(groups)}"
            pos = 0
            words = []
            for slen, exp in zip(lens, exps):
                chunk = groups[pos:pos + slen]
                pos += slen
                dec = "".join(k.get(t, "?") for t in chunk)
                dw += 1
                if dec == exp:
                    dc += 1
                words.append(dec)
                for t in chunk:
                    dt += 1
                    val_lines.append(f"{t}\t{k.get(t, '?')}")
            d_lines.append(f"{rid}\t{' '.join(groups)}\t->\t{' '.join(words)}")
        d_lines.append("")
        d_lines.append(f"# Total: {dt} tokens, {dc}/{dw} clean ({dc/dw:.3f})")
        if not args.check:
            (HERE / "texts" / f"{d}_decryption.txt").write_text("\n".join(d_lines) + "\n", encoding="utf-8")
        print(f"{d}: {dt} tokens, {dc}/{dw} clean ({dc/dw:.3f})")
        tot_w += dw
        tot_c += dc
        tot_tok += dt
    if not args.check:
        (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")
    print(f"TOTAL: {tot_tok} tokens, {tot_c}/{tot_w} clean ({tot_c/tot_w:.3f})")
    if args.check:
        assert tot_tok == 321, tot_tok
        assert tot_c == 47 and tot_w == 49, (tot_c, tot_w)
        print("CHECK OK")


if __name__ == "__main__":
    main()
