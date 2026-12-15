"""Deterministic decoder for targets/rakoczi1644/ using key.tsv and transcription_f08.txt."""
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def load_key(path):
    hom, nom = {}, {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["kind"] == "homophone":
                hom[row["token"]] = row["value"]
            else:
                nom[row["token"]] = row["value"]
    return hom, nom


def decode_line(line, hom, nom):
    # Split into clear blocks { ... } and cipher runs
    parts = re.split(r"(\{[^}]*\})", line)
    out = []
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("{") and part.endswith("}"):
            out.append(part)
            continue
        buf = []
        for tok in part.split():
            code, caret, suf = tok.partition("^")
            if code in nom:
                val = f"[{nom[code]}+{suf}]" if caret else f"[{nom[code]}]"
                buf.append(" " + val + " ")
            elif tok in hom:
                buf.append(hom[tok])
            else:
                buf.append(f" <{tok}> ")
        out.append(re.sub(r"\s+", " ", "".join(buf)).strip())
    return " ".join(out)


def main():
    hom, nom = load_key(ROOT / "key.tsv")
    lines = []
    for raw in (ROOT / "transcription_f08.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        tag, rest = s.split(" ", 1)
        dec = decode_line(rest, hom, nom)
        lines.append(f"{tag}  CIPHER: {rest}")
        lines.append(f"{tag}  DECODE: {dec}")
    (ROOT / "decryption_f08.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote decryption_f08.txt ({len(lines)//2} lines)")


if __name__ == "__main__":
    main()
