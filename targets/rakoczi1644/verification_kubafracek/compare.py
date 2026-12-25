"""Compare the blind transcription with transcription_f08.txt, and key.tsv with the reading of the facsimile.

Run from anywhere: python compare.py  (prints only; writes nothing)
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from decode import decode_line, load_key  # noqa: E402

# my shape name -> name in transcription_f08.txt
SAME = {
    "Z=": "barZ", "Z3": "barZ", "ocross": "crossO", "slams": "doubleS", "chi": "X",
    "lam": "lambda", "lam~": "lambda", "PI": "pi", "Qf": "loopQ", "O": "oval",
    "HH": "doubleH", "pnu": "stemhook", "ploop": "loopstem", "zeta": "curl?", "boxcross": "crossbox", "8": "eight",
}


def tokens(path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("L"):
            continue
        tag, rest = line.split(" ", 1)
        inside, toks = False, []
        for part in rest.replace("{", " { ").replace("}", " } ").split():
            if part == "{":
                inside = True
            elif part == "}":
                inside = False
            elif not inside:
                toks.append(part)
        out[tag] = toks
    return out


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader((x for x in f if not x.startswith("#")), delimiter="\t"))


blind, main = tokens(HERE / "blind_transcription.txt"), tokens(ROOT / "transcription_f08.txt")
groups = sign_ok = end_n = end_ok = 0
print("1. Blind transcription against transcription_f08.txt")
for tag in main:
    a, b = blind.get(tag, []), main[tag]
    if tag == "L19":  # the blind file counts the clear numerals 136000 and 3000 as groups
        a = [t for t in a if t not in ("136000", "3000")]
    if tag == "L25":  # the blind file does not mark D as clear
        a = [t for t in a if t != "D"]
        print("   L25: D before 1756: no brackets in the blind file, clear in the main file (left out of the count)")
    if len(a) != len(b):
        raise SystemExit(f"{tag}: {len(a)} against {len(b)} groups")
    for i, (x, y) in enumerate(zip(a, b), 1):
        xc, _, xe = x.rstrip("?").partition("^")
        yc, _, ye = y.partition("^")
        groups += 1
        if SAME.get(xc, xc) == yc:
            sign_ok += 1
        else:
            print(f"   {tag}.{i}: blind {x}, main {y}")
        if xe or ye:
            end_n += 1
            if xe.rstrip("?") == ye:
                end_ok += 1
            else:
                print(f"   {tag}.{i}: ending, blind {x}, main {y}")
        if x.endswith("?"):
            print(f"   {tag}.{i}: marked doubtful in the blind file: {x}")
print(f"   groups {sign_ok} of {groups} the same; endings {end_ok} of {end_n} the same")

hom, nom = load_key(ROOT / "key.tsv")
print("2. key.tsv against the facsimile, word codes")
book = {r["code"]: r for r in rows(HERE / "codebook_reading.tsv")}
pages = {r["token"]: r["source"].rsplit("p.", 1)[1] for r in rows(ROOT / "key.tsv")}


def plain(s):
    s = s.lower().strip("(): ").replace("(", "").replace(")", "").replace("ij", "ii").replace("ae", "e")
    s = s.replace("j", "i").replace("litterae", "literae").replace("littere", "litere")
    return s


same = 0
for code in sorted(set(book) | set(nom), key=int):
    a = plain(book[code]["entry"]) if code in book else None
    b = plain(nom[code]) if code in nom else None
    page = book[code]["page"] if code in book else None
    if a and b and (a == b or (a.endswith("al") and b.startswith(a))) and page == pages[code]:
        same += 1
    else:
        print(f"   {code}: facsimile p. {page} {a}; key.tsv p. {pages.get(code)} {b}")
print(f"   {same} of {len(set(book) | set(nom))} the same, entry and page")

print("3. key.tsv against the facsimile, letter table")
table = {}
for r in rows(HERE / "codebook_alphabet.tsv"):
    for col in ("n1", "n2", "n3", "cap", "sign"):
        table.setdefault(r[col], []).append(r["letter"])
used = {}
for tag, toks in main.items():
    for t in toks:
        used.setdefault(t, []).append(tag)
same = 0
for t in hom:
    if table.get(t) == [hom[t]]:
        same += 1
    else:
        print(f"   {t}: key.tsv {hom[t]}; facsimile {'/'.join(table.get(t, ['not in the table']))}; in the letter {len(used.get(t, []))}x {' '.join(used.get(t, []))}")
print(f"   {same} of {len(hom)} the same")

print("4. The two changed lines, decoded with decode.py and key.tsv")
for line in (HERE / "transcription_f08_v2.txt").read_text(encoding="utf-8").splitlines():
    if line[:3] in ("L21", "L22"):
        print("   " + line[:3] + " " + decode_line(line[4:], hom, nom))
