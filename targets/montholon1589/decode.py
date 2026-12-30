"""Mechanical decoder for Montholon's 1589 bare cipher letters (BnF Francais 4715, ff. 50r, 81r, 83r).

  python targets/montholon1589/decode.py          writes decryption_*.txt and validation.tsv
  python targets/montholon1589/decode.py --check  exits 1 if any generated file differs from disk
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("transcription_1589oct30.txt", "decryption_1589oct30.txt",
     "# Mechanical decode of BnF Francais 4715, no. 27, f. 50r (30 October 1589) using key.tsv (unedited)."),
    ("transcription_1589nov08.txt", "decryption_1589nov08.txt",
     "# Mechanical decode of BnF Francais 4715, no. 58, f. 81r (8 November 1589) using key.tsv (unedited)."),
    ("transcription_1589nov.txt", "decryption_1589nov.txt",
     "# Mechanical decode of BnF Francais 4715, no. 60, f. 83r ([?] November 1589) using key.tsv (unedited)."),
]


def load_key():
    key = {}
    kinds = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            key[sign] = val
            kinds[sign] = kind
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
    outputs = {}
    val_lines = [
        "# model: fr-1600-letters",
        "# source: transcription_1589oct30.txt, transcription_1589nov08.txt, transcription_1589nov.txt",
        "# note: token-by-token alignment from key.tsv across the three bare Montholon letters in BnF fr. 4715 (ff. 50r, 81r, 83r).",
    ]
    for src_name, dst_name, header in DOCS:
        rows = parse_transcription(HERE / src_name)
        lines = [header, "# Nomenclator codewords appear in [UPPERCASE]; unassigned codes appear as [?SIGN]."]
        for lbl, toks in rows:
            parts = []
            for t in toks:
                if t not in key:
                    raise KeyError(f"Unknown cipher sign {t!r} in {src_name} line {lbl}")
                v = key[t]
                k = kinds[t]
                if k == "open" or v == "?":
                    parts.append(f"[?{t}]")
                    val_lines.append(f"{t}\t?")
                elif k == "nomenclator":
                    parts.append(f"[{v.upper()}]")
                    val_lines.append(f"{t}\t{v}")
                else:
                    parts.append(v)
                    val_lines.append(f"{t}\t{v}")
            lines.append(f"{lbl}\t{''.join(parts)}")
        outputs[dst_name] = "\n".join(lines) + "\n"
    outputs["validation.tsv"] = "\n".join(val_lines) + "\n"
    return outputs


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
