#!/usr/bin/env python3
"""Spell the readings of pandolfini1514 307, 309, 310, 311 and 322 from the sign transcription.

    python spell.py                  per page: signs, signs that give the reading, signs that do not, letters with no sign
    python spell.py --list           the same, with every sign that does not fit and every letter that has no sign
    python spell.py --where F^~ B^1  every place of these signs, with the reading around it
    python spell.py --write          write decryption_<doc>.txt (values.tsv applied to the transcription, unedited)
                                     and spelled_<doc>.txt (under each sign, the letters it gives in the reading)
    python spell.py --check          stop with an error if one of those files differs from what --write would write

The values are in values.tsv, one row per sign, with its grade and source. Each page of the transcription
(transcription_<doc>.txt) is matched to the letters of its reading (reading_<doc>.md, section "Reading (Italian)") by
the alignment with the fewest faults: a sign whose values do not give the next letters costs 1, and so does a letter
of the reading that no sign gives. Where a sign has more than one value (2 = c or b), the alignment picks the one the
reading has. A good fit shows that the reading follows from the transcription and the values. It does not show that
the signs were transcribed right: for that the images are needed.

Standard library only, Python 3.8 or later. Written by Claude Opus 5.5 (Claude Code) for Attila Kormos, 21 Dec 2026.
"""
import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = ("307", "309", "310", "311", "322")
OPEN = "□"  # an unread group of the reading: ‹…›
TWO_R = "bare r: d or h"  # page flag: the h sign is not kept apart from bare r on this page


def normal(text):
    """Letters only, as the signs spell them: no accents, no spaces, j = i and u = v."""
    text = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", text).replace("j", "i").replace("v", "u")


def load_values(path=HERE / "values.tsv"):
    tables = {"vowel": {}, "consonant": {}, "word": {}, "code": {}, "double": {}}
    with open(path, encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            sign, kind = row["sign"], row["kind"]
            values = tuple(normal(v) for v in row["value"].split("/"))
            if kind == "consonant":
                tables[kind][sign] = (values, tuple(normal(v) for v in row["before_vowel"].split("/")))
            elif kind == "code":
                tables[kind][sign.strip(".")] = values
            else:
                tables[kind][sign] = values
    return tables


VALUES = load_values()


def options(token, flags=()):
    """The letters a sign can give, by values.tsv."""
    if token == "r" and TWO_R in flags:
        return ("d", "h")
    if token in VALUES["word"]:
        return VALUES["word"][token]
    if token.startswith("["):  # [etc] and the like: a word in clear inside the cipher line
        return ("",)
    code = re.fullmatch(r"\.(\w+)\.", token)
    if code:
        return VALUES["code"].get(code[1], (code[1],)) + (OPEN,)
    base, _, sup = token.partition("^")
    if base.endswith("#"):
        double = VALUES["double"].get(base[:-1])
        return double if double else (OPEN,)
    if base not in VALUES["consonant"] or (sup and sup not in VALUES["vowel"]):
        return (OPEN,)
    bare, before = VALUES["consonant"][base]
    if not sup:
        return bare
    return tuple(b + v for b in before for v in VALUES["vowel"][sup])


SKIP = re.compile(r"\[(?:clear|etc)[^\]]*\]|(?<![a-z])etc\.")  # text in clear, and "etc." written in clear in a cipher line
GROUP = re.compile(r"‹[^›]*›")
CODE = re.compile(r"(?<![^\s{*])\.(\d+)\.")  # .16. as a word (also inside the marks { } and ** **)


def letters(reading):
    """The reading as the signs spell it, with the place in the reading of every letter."""
    out, where, i = [], [], 0
    while i < len(reading):
        for pattern, value in ((SKIP, ""), (GROUP, OPEN), (CODE, None)):
            match = pattern.match(reading, i)
            if match:
                text = OPEN if value == OPEN else value if value is not None else normal("".join(VALUES["code"].get(match[1], (match[1],))[:1]))
                out += list(text)
                where += [(match.start(), match.end())] * len(text)
                i = match.end()
                break
        else:
            text = normal(reading[i])
            out += list(text)
            where += [(i, i + 1)] * len(text)
            i += 1
    return "".join(out), where


def sections(text, start=None, stop=None, mark=r"^### (c\. [\dr–v-]+)", flags=False):
    """Split a file into its pages: (folio, [lines]) in order. Sections of one folio are joined."""
    if start:
        text = text.split(start, 1)[1]
    if stop:
        text = text.split(stop, 1)[0]
    pages = {}
    folio = None
    for line in text.splitlines():
        head = re.match(mark, line)
        if head:
            folio = head[1]
            pages.setdefault(folio, [])
        elif folio:
            pages[folio].append(line)
    return pages


def load(doc):
    signs = sections((HERE / f"transcription_{doc}.txt").read_text(encoding="utf-8"), mark=r"^# ===== (c\. [\dr–v-]+)")
    read = sections((HERE / f"reading_{doc}.md").read_text(encoding="utf-8"), "## Reading (Italian)", "## English translation")
    assert list(signs) == list(read), f"{doc}: pages differ: {list(signs)} / {list(read)}"
    pages = []
    for folio, lines in signs.items():
        flags = tuple(line[1:].strip() for line in lines if line.startswith("#"))
        tokens = [(line.split(":")[0], i, t) for line in lines if re.match(r"^[A-Z]\d+\w*:", line)
                  for i, t in enumerate(line.split(":", 1)[1].split(), 1)]
        reading = " ".join(line for line in read[folio] if line.strip() and not line.startswith("#"))
        pages.append((folio, flags, tokens, reading))
    return pages


def align(tokens, text, flags):
    """The alignment with the fewest faults. A sign that does not fit costs 1, a letter with no sign costs 1."""
    inf, n = 10 ** 9, len(text)
    rows, back = [[0] + list(range(1, n + 1))], [[None] + [(0, j - 1, None) for j in range(1, n + 1)]]
    for k, (_, _, token) in enumerate(tokens, 1):
        row, step = [inf] * (n + 1), [None] * (n + 1)
        values = [v.replace("v", "u") for v in options(token, flags)]
        previous = rows[-1]
        for j in range(n + 1):
            best, why = previous[j] + 1, (k - 1, j, False)
            for value in values:
                i = j - len(value)
                if i >= 0 and previous[i] < best and text[i:j] == value:
                    best, why = previous[i], (k - 1, i, value)
            if j and row[j - 1] + 1 < best:
                best, why = row[j - 1] + 1, (k, j - 1, None)
            row[j], step[j] = best, why
        rows.append(row)
        back.append(step)
    k, j, fit, extra = len(tokens), n, {}, []
    while (k, j) != (0, 0):
        pk, pj, why = back[k][j]
        if why is None:
            extra.append((k - 1, pj, text[pj:j]))  # a letter with no sign, after sign k - 1
        else:
            fit[k - 1] = (why, pj)  # (value or False, place in the text)
        k, j = pk, pj
    return fit, extra[::-1]


def run(doc):
    for folio, flags, tokens, reading in load(doc):
        text, where = letters(reading)
        fit, extra = align(tokens, text, flags)
        yield folio, flags, tokens, reading, text, where, fit, extra


def context(reading, where, a, b, width=28):
    left, right = where[a][0], where[b - 1][1] if b > a else where[a][0]
    return f"…{reading[max(0, left - width):left]}[{reading[left:right]}]{reading[right:right + width]}…".replace("\n", " ")


def columns(label, cells):
    widths = [max(len(t), len(c)) for t, c in cells]
    return [f"{label + ':':5} " + " ".join(t.ljust(w) for (t, _), w in zip(cells, widths)).rstrip(),
            f"{'':5} " + " ".join(c.ljust(w) for (_, c), w in zip(cells, widths)).rstrip()]


def key_output(token, flags=()):
    """What values.tsv gives for a sign, with nothing chosen: every value, [17] for a code with no value."""
    code = re.fullmatch(r"\.(\w+)\.", token)
    if code:
        return "/".join(VALUES["code"][code[1]]) if code[1] in VALUES["code"] else f"[{code[1]}]"
    return "/".join("?" if v == OPEN else v for v in options(token, flags))


def decryption(doc):
    """The unedited output of values.tsv on the transcription, sign by sign."""
    out = [f"# Decryption of {doc}: values.tsv applied to transcription_{doc}.txt sign by sign, unedited (spell.py --write).",
           "# Where values.tsv gives a sign two values, both are shown (c/b); [17] = a code with no value; ? = a sign",
           "# that has no value in values.tsv; a blank = no value (a closing mark or [etc]). The reading is reading_" + doc + ".md;",
           "# where it departs from this output is shown in spelled_" + doc + ".txt and listed by python spell.py --list.", ""]
    for folio, flags, tokens, reading in load(doc):
        out.append(f"# ===== {folio} =====")
        out += [f"# {flag}" for flag in flags if flag == TWO_R]
        lines = {}
        for label, _, token in tokens:
            lines.setdefault(label, []).append((token, key_output(token, flags)))
        for label, cells in lines.items():
            out += columns(label, cells)
        out.append("")
    return "\n".join(out)


def spelled(doc):
    """Each transcription line, and under it the letters each sign gives in the reading."""
    out = [f"# Spelling of {doc}, written by spell.py from transcription_{doc}.txt, values.tsv and reading_{doc}.md.",
           "# Under each sign: the letters it gives in the reading (where a sign has two values, the one the reading has).",
           "# ?x/y = the sign does not give the reading here (its values are x or y); +abc = letters of the reading that no",
           "# sign gives, after the sign they follow; □ = an unread group; a blank = no value (a closing mark or [etc]).", ""]
    for folio, flags, tokens, reading, text, where, fit, extra in run(doc):
        out.append(f"# ===== {folio} =====")
        after = {}
        for k, _, letters_ in extra:
            after.setdefault(k, []).append(letters_)
        lines = {}
        for k, (label, _, token) in enumerate(tokens):
            value, j = fit[k]
            cell = value if value is not False else "?" + "/".join(options(token, flags))
            cell += "".join("+" + x for x in after.get(k, []))
            lines.setdefault(label, []).append((token, cell))
        for label, cells in lines.items():
            out += columns(label, cells)
        out.append("")
    return "\n".join(out)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--where", nargs="+", metavar="SIGN")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write or args.check:
        stale = []
        for doc in DOCS:
            for path, text in ((HERE / f"decryption_{doc}.txt", decryption(doc)), (HERE / f"spelled_{doc}.txt", spelled(doc))):
                if args.write:
                    path.write_text(text, encoding="utf-8", newline="\n")
                    print("written:", path.name)
                elif not path.exists() or path.read_text(encoding="utf-8") != text:
                    stale.append(path.name)
        if stale:
            raise SystemExit("not current: " + ", ".join(stale) + " (run: python spell.py --write)")
        return
    total = bad = missing = 0
    for doc in DOCS:
        for folio, flags, tokens, reading, text, where, fit, extra in run(doc):
            if args.where:
                for k, (label, i, token) in enumerate(tokens):
                    if token in args.where:
                        value, j = fit[k]
                        shown = value if value is not False else "does not fit"
                        print(f"{doc} {label:4} {folio:9} sign {i:2}  {token} = {shown:14} "
                              f"{context(reading, where, j, j + len(value or ''))}")
                continue
            misfit = [k for k in fit if fit[k][0] is False]
            total, bad, missing = total + len(tokens), bad + len(misfit), missing + len(extra)
            print(f"{doc} {folio:9} {len(tokens):5} signs, {len(tokens) - len(misfit):5} give the reading, "
                  f"{len(misfit)} do not, {len(extra)} letters have no sign")
            if args.list:
                for k in sorted(misfit):
                    label, i, token = tokens[k]
                    j = fit[k][1]
                    print(f"    {label} sign {i}: {token} = {'/'.join(options(token, flags))}, reading "
                          f"{context(reading, where, j, j)}")
                for k, j, letters_ in extra:
                    label = tokens[k][0] if k >= 0 else tokens[0][0]
                    print(f"    {label}: no sign for '{letters_}' {context(reading, where, j, j + len(letters_))}")
    if not args.where:
        print(f"all {total:,} signs, {total - bad:,} give the reading, {bad} do not, {missing} letters have no sign")


if __name__ == "__main__":
    main()
