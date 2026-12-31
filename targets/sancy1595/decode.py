"""Mechanical decoder for Sancy's December 1595 bare cipher dispatch (BnF Francais 7126, ff. 85r-86v).

Implements Bongars's contemporary key sheet BnF Francais 7131, f. 241r (Cryptiana no. 15) and its
cleaned contemporary copy f. 259r (Cryptiana no. 26).

  python targets/sancy1595/decode.py          writes decryption.txt and validation.tsv
  python targets/sancy1595/decode.py --check  exits 1 if any generated file differs from disk
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    kinds = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            key[sign] = row["value"].strip()
            kinds[sign] = row["kind"].strip()
    return key, kinds


def parse_transcription(path):
    rows = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lbl, body = s.split("\t", 1)
        rows.append((lbl.strip(), body.strip().split()))
    return rows


def build_outputs():
    key, kinds = load_key()
    rows = parse_transcription(HERE / "transcription.txt")

    dec_lines = [
        "# Mechanical decode of BnF Francais 7126, ff. 85r-86r (Sancy to Bongars, Dec 1595) using key.tsv (fr. 7131 ff. 241r, 259r).",
        "# Nomenclator words and entities appear in [UPPERCASE].",
    ]
    val_lines = [
        "# model: fr-1600-letters",
        "# source: transcription.txt",
        "# note: token-by-token alignment from key.tsv across all bare interspersed cipher segments on ff. 85r-86r.",
    ]

    for lbl, toks in rows:
        parts = []
        for t in toks:
            if t not in key:
                raise KeyError(f"Unknown cipher sign {t!r} in line {lbl}")
            v = key[t]
            k = kinds[t]
            if k == "nomenclator":
                parts.append(f"[{v.upper()}]")
            else:
                parts.append(v)
            val_lines.append(f"{t}\t{v}")
        dec_lines.append(f"{lbl}\t{''.join(parts)}")

    return {
        "decryption.txt": "\n".join(dec_lines) + "\n",
        "validation.tsv": "\n".join(val_lines) + "\n",
    }


def main():
    check = "--check" in sys.argv
    outputs = build_outputs()
    bad = 0
    for name, content in outputs.items():
        path = HERE / name
        if check:
            ok = path.exists() and path.read_text(encoding="utf-8") == content
            print(f"{name}: {'OK' if ok else 'DIFFERS'}")
            bad += not ok
        else:
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(content)
            print(f"Wrote {name} ({len(content)} bytes)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
