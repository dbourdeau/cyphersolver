"""Mechanical decoder for Beaumont's 8 February 1603 cipher letter (BnF Francais 7131, f. 256r).

Implements the contemporary key sheet BnF Francais 7131, f. 243r (Cryptiana no. 16), including
its two active control signs: 4_x (doubles the preceding sign) and pi_c (cancels the preceding sign).

  python targets/beaumont1603/decode.py          writes decryption.txt and validation.tsv
  python targets/beaumont1603/decode.py --check  exits 1 if any generated file differs from disk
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


def decode_tokens(toks, key, kinds):
    """Apply key.tsv mechanically, executing @DBL (4_x) and @CANCEL (pi_c)."""
    out = []
    for t in toks:
        if t not in key:
            raise KeyError(f"Unknown cipher sign {t!r}")
        v = key[t]
        k = kinds[t]
        if k == "control" and v == "@DBL":
            if out:
                out.append(out[-1])
        elif k == "control" and v == "@CANCEL":
            if out:
                out.pop()
        elif k == "open" or v == "?":
            out.append(("[?BLOT]", "open", t))
        elif k == "nomenclator":
            out.append((f"[{v.upper()}]", "nomenclator", t))
        else:
            out.append((v, "letter", t))
    return out


def build_outputs():
    key, kinds = load_key()
    rows = parse_transcription(HERE / "transcription.txt")

    dec_lines = [
        "# Mechanical decode of BnF Francais 7131, f. 256r (8 February 1603) using key.tsv (f. 243r, unedited).",
        "# Nomenclator words appear in [UPPERCASE]; control signs 4_x (@DBL) and pi_c (@CANCEL) are applied mechanically; ?BLOT is an illegible ink erasure.",
    ]
    val_lines = [
        "# model: fr-1600-letters",
        "# source: transcription.txt",
        "# note: static substitution pairs from BnF fr. 7131 f. 256r (control signs 4_x/@DBL, cancelled la_x+pi_c, and illegible ?BLOT marked ? so validation tests pure key.tsv substitution).",
    ]

    for lbl, toks in rows:
        decoded = decode_tokens(toks, key, kinds)
        dec_lines.append(f"{lbl}\t{''.join(item[0] for item in decoded)}")

        # For validation.tsv, mark control signs (4_x, pi_c), the sign cancelled by pi_c, and ?BLOT as ?
        i = 0
        while i < len(toks):
            t = toks[i]
            if i + 1 < len(toks) and key[toks[i + 1]] == "@CANCEL":
                val_lines.append(f"{t}\t?")
                val_lines.append(f"{toks[i + 1]}\t?")
                i += 2
                continue
            k = kinds[t]
            v = key[t]
            if k in ("control", "open") or v == "?":
                val_lines.append(f"{t}\t?")
            else:
                val_lines.append(f"{t}\t{v}")
            i += 1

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
