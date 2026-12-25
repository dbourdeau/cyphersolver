"""Apply key_extended.tsv to the three Falces letters; check extended.txt and the readings.

    python3 targets/falces1680/extended.py            check the committed outputs and count the words
    python3 targets/falces1680/extended.py --write    write texts/*/extended.txt

The output is the table applied group by group, unedited. In reading.txt anything the table does not give for the
signs as transcribed stands in square brackets, and a word with a bracket counts as a hole.
"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATES = ("1680-04-27", "1680-08-10", "1681-08-10")


def label(token, date):
    """One label per shape: the three transcriptions name some shapes differently (NOTES.md)."""
    t = token if token in ("f/", "if/", "f/?", "if/?") else re.split(r"[/|]", token)[0]
    t = t.rstrip("?'") or "?"
    if date == "1680-08-10":
        t = {"l": "10"}.get(t, t)
    if date == "1681-08-10":
        t = {"lo": "10", "ij": "iy", "xo": "x"}.get(t, t)
        t = re.sub(r"^t(?=\d)", "1", t)
    return t


def groups(date):
    choices = {}
    with (ROOT / "choices.tsv").open(encoding="utf-8", newline="") as stream:
        for r in csv.DictReader(stream, delimiter="\t"):
            choices[r["date"], r["line"], int(r["slot"])] = (r["first"], r["used"])
    out = []
    for raw in (ROOT / "texts" / date / "cipher.txt").read_text(encoding="utf-8").splitlines():
        if date == "1681-08-10":
            m = re.match(r"(\d{4}[LR]) (L\d\d): (.*)", raw)
            if not m:
                continue
            line = m[1] + m[2][1:]
            cells = [c for c in re.sub(r"\{[^}]*\}", "", m[3]).split() if c not in ",.:;=" and c != "[gutter]"]
        else:
            line, *cells = raw.split()
        for slot, token in enumerate(cells, 1):
            struck = token.startswith("[") or token.rstrip("?").endswith("-")
            sign = None if struck else label(token, date)
            if (date, line, slot) in choices:
                first, used = choices[date, line, slot]
                if (sign or "×") != first:
                    sys.exit(f"choices.tsv: {date} {line}.{slot} is {sign}, not {first}")
                sign = None if used == "×" else used
            out.append((line, slot, token, sign))
    return out


def load_key():
    with (ROOT / "key_extended.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    key = {r["sign"]: r["output"] for r in rows if r["output"] != "?"}
    if len({r["sign"] for r in rows}) != len(rows):
        sys.exit("key_extended.tsv: a sign is listed twice")
    return key


def decode(date, key):
    """Lines of outputs: ? unknown, × struck, ∅ no letters. que before a letter or syllable in i gives qu; nuestro before a gives nuestr."""
    g = groups(date)
    vals = ["×" if s is None else key.get(s, "?") for *_, s in g]
    for i in range(len(vals) - 1):
        if vals[i] == "que" and re.match("i.?.?$", vals[i + 1]):
            vals[i] = "qu"
        if vals[i] == "nuestro" and vals[i + 1].startswith("a"):
            vals[i] = "nuestr"
    lines = {}
    for (line, *_), v in zip(g, vals):
        lines.setdefault(line, []).append(v)
    return lines


def fold(text):
    text = unicodedata.normalize("NFKD", text.lower().replace("ç", "z").replace("ñ", "n"))
    return re.sub("[^a-z?]", "", text).translate(str.maketrans("vjy", "uii"))


def words(date, lines):
    """Check every reading line against the output and return (words, holes)."""
    text = {}
    for raw in (ROOT / "texts" / date / "reading.txt").read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.startswith("#"):
            line, body = raw.split(None, 1)
            text[line] = body
    if list(text) != list(lines):
        sys.exit(f"{date}: reading.txt and extended.txt do not have the same lines")
    joined = ""
    for line, body in text.items():
        out = "".join(fold(v) for v in lines[line] if v not in "×∅")
        pattern = "".join(r"[a-z?]*?" if p.startswith("[") else re.escape(fold(p))
                          for p in re.split(r"(\[[^]]*\])", body.replace("=", "")))
        if not re.fullmatch(pattern, out):
            sys.exit(f"{date} {line}: the reading leaves the output\n  {body}\n  {out}")
        joined += body[:-1] if body.endswith("=") else body + " "
    found = [w for w in joined.split() if re.search(r"[^\W\d_]|\[", w)]
    return found, [w for w in found if "[" in w]


def main():
    key = load_key()
    total = bad = 0
    for date in DATES:
        lines = decode(date, key)
        rendered = "".join(f"{k} {' '.join(v)}\n" for k, v in lines.items())
        path = ROOT / "texts" / date / "extended.txt"
        if "--write" in sys.argv:
            path.write_text(rendered, encoding="utf-8")
        elif path.read_text(encoding="utf-8") != rendered:
            sys.exit(f"{path.name} mismatch for {date}")
        flat = [v for row in lines.values() for v in row if v != "×"]
        note = f"{date}  {len(flat) - flat.count('?')}/{len(flat)} groups with a value"
        if (ROOT / "texts" / date / "reading.txt").exists():
            w, h = words(date, lines)
            total, bad = total + len(w), bad + len(h)
            note += f"; {len(w) - len(h)}/{len(w)} words read ({1 - len(h) / len(w):.1%}), {len(h)} holes"
            if "--holes" in sys.argv:
                note += "\n  " + " | ".join(h)
        print(note)
    if total:
        print(f"All three: {total - bad}/{total} words read ({1 - bad / total:.1%})")


if __name__ == "__main__":
    main()
