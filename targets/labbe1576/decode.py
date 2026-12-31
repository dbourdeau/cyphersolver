"""Mechanical decoder for Docteur Desiderio l'Abbe's 1576-1578 numerical cipher (labbe1576).

Applies key.tsv to transcription.txt across all four bare letters in BnF Cinq Cents de
Colbert 398 (pp. 377-384, 403-406, 518-522, 575-576).

  python targets/labbe1576/decode.py          writes decryption.txt and validation.tsv
  python targets/labbe1576/decode.py --check  exits 1 if any generated file differs from disk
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
            s = row["sign"].strip()
            v = row["value"].strip()
            k = row["kind"].strip()
            key[s] = " " if k == "separator" else v
            kinds[s] = k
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
        "# Mechanical decode of BnF Cinq Cents de Colbert 398 (pp. 377-384, 403-406, 518-522, 575-576) using key.tsv (unedited).",
        "# Word divider .7. decodes to a space.",
    ]
    val_lines = [
        "# model: fr-1600-letters",
        "# source: transcription.txt",
        "# note: static substitution pairs from four bare letters in BnF Cinq Cents de Colbert 398 (.7. word divider omitted as - so docs/_validate.py scores pure letter and word codes).",
    ]

    for lbl, toks in rows:
        out_chars = []
        for t in toks:
            if t not in key:
                raise KeyError(f"Unknown cipher sign {t!r} on {lbl}")
            v = key[t]
            k = kinds[t]
            if k == "separator":
                out_chars.append(" ")
                val_lines.append(f"{t}\t-")
            else:
                out_chars.append(v)
                val_lines.append(f"{t}\t{v}")
        dec_lines.append(f"{lbl}\t{''.join(out_chars)}")

    return "\n".join(dec_lines) + "\n", "\n".join(val_lines) + "\n"


def main():
    check = "--check" in sys.argv
    dec_text, val_text = build_outputs()
    targets = [
        (HERE / "decryption.txt", dec_text),
        (HERE / "validation.tsv", val_text),
    ]
    bad = False
    for path, content in targets:
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                print(f"{path.name}: DIFFERS")
                bad = True
            else:
                print(f"{path.name}: OK")
        else:
            path.write_text(content, encoding="utf-8")
            print(f"wrote {path.name}")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
