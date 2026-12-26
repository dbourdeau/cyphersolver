#!/usr/bin/env python3
"""
Deterministic WE028 decoder for NARA RG 59, Microfilm M34, Roll 17, Frames 213-214
("New Cypher / No 6." — Secret Note enclosed in William H. Crawford to James Monroe,
Paris, 15 August 1813). By Joshua Farrow (warrofua), issue #4124, CC BY 4.0; paths changed by the maintainers.
Run: python decode.py > decryption.txt

Codebook: WE028 (1803 U.S. State Department 1,600-element code; 1385 = 'the'),
loaded from the NARA M97 roll 13 primary-source transcription CSV (1,600 entries).
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEBOOK_CSV = HERE.parents[1] / "morris1813/beling/key/codebook_M97_13_transcription.csv"
NUMBERS_FILE = HERE / "transcription.txt"

# Documented WE028 historical sheet note: code 846 is transcribed 'disc' on M97/UMW
# (cursive c/e ambiguity) but is used as 'dise' in 'merchandise' (F213R-L17, F214L-L06).
# We keep raw codebook readings literal and show diacritic transformations transparently.

TOKEN_RE = re.compile(r"\[(?:ins|del):[^\]]+\]|[^\s]+")

def load_we028(path: Path) -> dict[int, str]:
    table: dict[int, str] = {}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            table[int(row["code_number"])] = row["reading"]
    return table

def apply_marks(base: str, marks: list[str], num: int) -> str:
    out = base
    for m in marks:
        if m == "_+":
            # Doubles final letter unless already doubled (e.g. al->all, ful->full, les->less, f->ff, mit->mitt, fre->free)
            if out and not (len(out) >= 2 and out[-1].lower() == out[-2].lower()):
                out = out + out[-1]
            out = f"{out}[+dbl]"
        elif m == "_v":
            # Letter-withdrawal mark: drops 1 letter (final t in cent/merchant/vest; interior h in thing, a in coast)
            out = f"{out}[-drop]"
        elif m == "°":
            out = f"{out}[+s]"
        elif m == "^":
            out = f"{out}[+d/ed]"
    return out

def decode_group(tok: str, table: dict[int, str]) -> tuple[str, int | None, bool]:
    raw = tok.rstrip(".")
    note = ""
    m_note = re.search(r"(\[(?:blot|sic:[^\]]+)\])", raw)
    if m_note:
        note = m_note.group(1)
        raw = raw.replace(note, "")

    underline = False
    if raw.startswith("_"):
        underline = True
        raw = raw[1:]

    marks = []
    while True:
        if raw.endswith("°"):
            marks.append("°")
            raw = raw[:-1]
        elif raw.endswith("^"):
            marks.append("^")
            raw = raw[:-1]
        elif raw.endswith("_+"):
            marks.append("_+")
            raw = raw[:-2]
        elif raw.endswith("_v"):
            marks.append("_v")
            raw = raw[:-2]
        else:
            break
    marks.reverse()

    if not raw.isdigit():
        return f"<{tok}>", None, True

    num = int(raw)
    if num not in table or table[num] == "":
        return f"<{num}>", num, True

    val = apply_marks(table[num], marks, num)
    if underline:
        val = f"_{val}_"
    if note:
        val = f"{val}{note}"
    return val, num, False

def main():
    table = load_we028(CODEBOOK_CSV)
    print(f"Loaded WE028 codebook: {len(table)} entries (1385={table.get(1385)!r})")
    print("=" * 88)

    total_groups = 0
    unique_codes: set[int] = set()
    unknown_codes: list[int] = []
    line_count = 0

    with NUMBERS_FILE.open(encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#") or line.startswith("Header:"):
                continue
            if line.startswith("==="):
                print("\n" + line)
                continue
            if ":" not in line:
                continue
            label, body = line.split(":", 1)
            line_count += 1
            tokens = TOKEN_RE.findall(body.strip())
            out_tokens = []
            for tok in tokens:
                if tok.startswith("[ins:"):
                    inner = tok[5:-1].strip()
                    parts = []
                    for sub in inner.split():
                        dec, num, is_unk = decode_group(sub, table)
                        total_groups += 1
                        if num is not None:
                            unique_codes.add(num)
                        if is_unk and num is not None:
                            unknown_codes.append(num)
                        parts.append(dec)
                    out_tokens.append(f"[INS: {' '.join(parts)}]")
                elif tok.startswith("[del:"):
                    out_tokens.append(tok)
                else:
                    dec, num, is_unk = decode_group(tok, table)
                    total_groups += 1
                    if num is not None:
                        unique_codes.add(num)
                    if is_unk and num is not None:
                        unknown_codes.append(num)
                    out_tokens.append(dec)
            print(f"{label}: {' '.join(out_tokens)}")

    print("\n" + "=" * 88)
    print(f"Lines decoded          : {line_count}")
    print(f"Total code groups      : {total_groups}")
    print(f"Distinct WE028 numbers : {len(unique_codes)}")
    print(f"Unknown / unresolved   : {unknown_codes} (count={len(unknown_codes)})")

if __name__ == "__main__":
    main()
