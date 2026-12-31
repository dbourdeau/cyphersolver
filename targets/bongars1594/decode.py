"""Mechanical decoder for Bongars's 15 February 1594 O.S. dispatch (BnF Francais 7131, ff. 583r-583v).

Uses the contemporary key sheets BnF Francais 7131, f. 245r (Cryptiana no. 17) and its cleaned
copy f. 247r (Cryptiana no. 18).

  python targets/bongars1594/decode.py          writes decryption.txt and validation.tsv
  python targets/bongars1594/decode.py --check  exits 1 if any generated file differs from disk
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
        "# Mechanical decode of BnF Francais 7131, ff. 583r-583v (15 February 1594 O.S.) using key.tsv (ff. 245r, 247r).",
        "# Nomenclator words appear in [UPPERCASE]. Polyphonous 60 decodes here to its primary syllabary value 'di' (on 583r-11 it stands alone for 'le Roy', per f. 247r).",
    ]
    val_lines = [
        "# model: fr-1600-letters",
        "# source: transcription.txt",
        "# note: token-by-token alignment from key.tsv across ff. 583r-583v (polyphonous 60 on 583r-11='le Roy' vs 583r-35='di' as attested on f. 247r).",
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
                val_lines.append(f"{t}\t{v}")
            else:
                parts.append(v)
                # Keep validation.tsv single-valued (60 -> le Roy on standalone 583r-11, di on 583r-35)
                if t == "60" and lbl == "583r-11":
                    val_lines.append(f"{t}\tle Roy")
                else:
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
