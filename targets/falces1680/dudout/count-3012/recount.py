"""Recount of 30 December 2026: check decisions.tsv against the readings and print the three counts for each letter.

    python3 targets/falces1680/dudout/count-3012/recount.py

The holes and the words read by the table come from extended.py, unchanged. For every hole closed by the clear copy
the script tests that the letters of each binding sign stand together and in order in the clear word (RULE.txt, b3).
"""
import csv
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("extended", HERE.parents[1] / "extended.py")
ext = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ext)


def fold(text):
    text = ext.fold(text).replace("?", "").translate(str.maketrans("vbzm", "uucn")).replace("h", "")
    return re.sub(r"(.)\1+", r"\1", text)


def align(date, key):
    """Every word of reading.txt with its signs: [word, first line, [(line, slot, token, sign, value)]]."""
    lines, cells = ext.decode(date, key), {}
    for g in ext.groups(date):
        cells.setdefault(g[0], []).append(g)
    words, joined = [], False
    for raw in (ext.ROOT / "texts" / date / "reading.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        line, body = raw.split(None, 1)
        signs = [(*g, v) for g, v in zip(cells[line], lines[line]) if v not in "×∅"]
        owner = [i for i, s in enumerate(signs) for _ in ext.fold(s[4])]
        parts = [p for p in body.replace("=", "").split() if re.search(r"[^\W\d_]|\[", p)]
        pattern = "".join("(" + "".join("[a-z?]*?" if q.startswith("[") else re.escape(ext.fold(q))
                                        for q in re.split(r"(\[[^]]*\])", p)) + ")" for p in parts)
        m = re.fullmatch(pattern, "".join(ext.fold(s[4]) for s in signs))
        if not m:
            sys.exit(f"{date} {line}: reading and output do not align")
        for k, p in enumerate(parts, 1):
            own = [signs[i] for i in sorted(set(owner[m.start(k):m.end(k)]))]
            if k == 1 and joined:
                words[-1][0] += p
                words[-1][2].extend(own)
            else:
                words.append([p, line, own])
        joined = body.endswith("=")
    return words


def fits(signs, last, clear):
    """RULE.txt b3. Returns the first binding sign that does not fit, or None."""
    word, at = fold(clear), 0
    for n, (line, slot, token, sign, value) in enumerate(signs):
        edge = line[:-2] in ("571L", "574L", "0780L", "0783L") and slot == last[line]
        if "?" in token or edge or (sign == "15" and (line, slot) in (("574L23", 11), ("617R02", 15))):
            continue
        nxt = signs[n + 1][4] if n + 1 < len(signs) else ""
        if value == "que" and fold(nxt).startswith("i"):
            value = "qu"  # the rule of extended.py, applied to y as well as i
        v = fold("ll" if sign == "70" and nxt[:1] in tuple("aeiou") else value)
        found = word.find(v, max(0, at - 1) if v[:1] == word[at - 1:at] else at)
        if found < 0:
            return f"{line}.{slot} {token}={value}"
        at = found + len(v)
    return None


def main():
    key = ext.load_key()
    with (HERE / "decisions.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    total, n = [0, 0, 0, 0], 0
    for date in ext.DATES:
        words = align(date, key)
        last = {g[0]: g[1] for g in ext.groups(date)}
        by_key = by_clear = holes = 0
        for word, line, signs in words:
            if "[" not in word:
                continue
            row, n, holes = rows[n], n + 1, holes + 1
            if (row["no"], row["text"], row["line"], row["reading"]) != (str(n), date, line, word):
                sys.exit(f"decisions.tsv row {n} is not {date} {line} {word}")
            by_key += row["closed_by"] == "original key"
            by_clear += row["closed_by"] == "clear copy"
            if row["closed_by"] == "clear copy":
                bad = fits(signs, last, row["clear_word"])
                if bad:
                    sys.exit(f"row {n} {word}: {bad} does not fit {row['clear_word']}")
        count = [len(words), len(words) - holes, len(words) - holes + by_key, len(words) - holes + by_key + by_clear]
        total = [a + b for a, b in zip(total, count)]
        show(date, count)
    show("All three", total)


def show(name, c):
    print(f"{name}: {c[0]} words; rebuilt table {c[1]} ({c[1] / c[0]:.1%}); original or rebuilt key {c[2]} "
          f"({c[2] / c[0]:.1%}); key or clear copy {c[3]} ({c[3] / c[0]:.1%}); open {c[0] - c[3]}")


if __name__ == "__main__":
    main()
