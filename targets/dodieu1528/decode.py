"""Mechanical decoder for Dodieu's Cipher 1 (BnF Français 20506, ff. 49r-50r and ff. 52r-53r).

  python targets/dodieu1528/decode.py          writes decryption_1528jul26.txt, decryption_1529jun15.txt, validation.tsv
  python targets/dodieu1528/decode.py --check  exits 1 if any generated file differs from disk
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    ("transcription_1528jul26.txt", "decryption_1528jul26.txt",
     "# Mechanical decode of BnF Français 20506, ff. 49r-50r (26 July 1528) using key.tsv (unedited)."),
    ("transcription_1529jun15.txt", "decryption_1529jun15.txt",
     "# Mechanical decode of BnF Français 20506, ff. 52r-53r (15 June 1529) using key.tsv (unedited)."),
]


def load_key():
    key = {}
    kinds = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            key[sign] = "" if val == "-" else val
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
        "# model: fr-1530-despatches",
        "# source: transcription_1528jul26.txt, transcription_1529jun15.txt",
        "# note: token-by-token alignment from key.tsv across both bare Dodieu Cipher 1 dispatches (BnF fr. 20506 ff. 49r-50r and ff. 52r-53r).",
    ]
    for src_name, dst_name, header in DOCS:
        rows = parse_transcription(HERE / src_name)
        lines = [header, "# Nulls are omitted; nomenclator codewords appear in [UPPERCASE]."]
        for lbl, toks in rows:
            parts = []
            for t in toks:
                if t not in key:
                    raise KeyError(f"Unknown cipher sign {t!r} in {src_name} line {lbl}")
                v = key[t]
                k = kinds[t]
                if k == "null":
                    val_lines.append(f"{t}\t-")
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
            path.write_text(content, encoding="utf-8")
            print(f"Wrote {name} ({len(content)} bytes)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
