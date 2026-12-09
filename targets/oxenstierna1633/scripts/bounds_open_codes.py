#!/usr/bin/env python3
"""Alphabetical bounds for the open nomenclator codes of R4339 (targets/oxenstierna1633).

The 1633 nomenclator numbers its entries in the alphabetical order of German headwords.
This script (1) tests that claim on every glossed number code and (2) lists, for each
number code of R4339 that has no value, the nearest glossed neighbour below and above it.
The result is a range of German headwords, never a value: nothing here goes into
decode_r4339.txt or reading.md.

Inputs: key.tsv, key_additions_r4340_f32r.tsv, decode_r4339.txt (repo files only).
The German headwords in HEADWORD are inferences from the Swedish or Latin gloss words;
None means no German headword is proposed, and that code is not used as a bound.

Usage:
  python3 targets/oxenstierna1633/scripts/bounds_open_codes.py           # print
  python3 targets/oxenstierna1633/scripts/bounds_open_codes.py --write   # write bounds_open_codes.md
  python3 targets/oxenstierna1633/scripts/bounds_open_codes.py --check   # verify bounds_open_codes.md
"""
from __future__ import annotations

import csv
import pathlib
import re
import sys

TARGET = pathlib.Path(__file__).resolve().parent.parent
OUT = TARGET / "bounds_open_codes.md"

# code -> (German headword or None, True if the headword is a plain cognate of the gloss)
HEADWORD = {
    "119 1/2": ("aber", False), "199": ("alle", True), "203": ("allhier", False),
    "307": ("Armee", True), "449": (None, False), "523": ("Bestallung", True),
    "572": ("Bischof", True), "618": ("Bremen", True), "720": ("cassiren", True),
    "774": ("Commando", True), "867": ("Courage", True), "1231": ("Erzbischof", True),
    "1328": ("Feind", True), "1332": ("Feldmarschall", True), "1473": ("Fuerst", True),
    "1504": ("Garnison", True), "1523": ("Gefahr", False), "1564": ("Gemuether", True),
    "1643": (None, False), "1640": ("Gnade", True), "1745": ("Gott", True),
    "1763": ("Hamburg", True), "1780": (None, False), "1825": ("Herzog", True),
    "1831": ("Herzog von Holstein", True), "1905": ("Hoffnung", False), "1917": ("Holstein", True),
    "1925": ("Hundert", True), "2080": ("kein", True), "2086": ("Kind", True),
    "2103": ("Koenigin", False), "2170 1/2": ("Landgraf", True), "2278 1/2": ("Luebeck", True),
    "2337": (None, False), "2522": ("Neustadt", True), "2595": ("ohne", False),
    "2749": ("Port", True), "2940": ("Reichsthaler", True), "2983": ("restituiren", True),
    "3105": ("Schlesien", True), "3143": ("Schweden", False), "315[?5]": ("sechs", True),
    "3185": ("sich", True), "3192": ("Sieg", False), "3234": ("Status", True),
    "3319": (None, False), "3488": ("verehren", False), "3597": ("Victualien", True),
    "3710": ("Ursachen", False),
}
NO_HEADWORD_NOTE = {
    "449": "gloss Officerer; lies between Armee and Bestallung, so the headword is not Officier (Befehlshaber would fit)",
    "1643": "gloss H. N:de; stands just above 1640 nadh (Gnade; read 1648 until 8 Dec 2026), so a word of the Gnade family, likely Gnaden",
    "1780": "gloss Hart. (before Holsten); lies between Hamburg and Herzog, and 1825 is already Hertig",
    "2337": "gloss maritima loca; lies between Luebeck and Neustadt (a Meer- word would fit)",
    "3319": "gloss Salvius; lies between Status and verehren, where no S-a word can stand: the one clear exception",
}


def num(code: str) -> float:
    m = re.match(r"(\d+)(?:\[\?(\d)\])?( 1/2)?", code)
    return int(m.group(1) + (m.group(2) or "")) + (0.5 if m.group(3) else 0.0)


def sortkey(word: str) -> str:
    # old alphabet: u and v one letter, i and j one letter; case and spaces ignored
    return word.lower().replace(" ", "").replace("v", "u").replace("j", "i")


def anchors(with_additions: bool):
    rows = []
    files = ["key.tsv"] + (["key_additions_r4340_f32r.tsv"] if with_additions else [])
    for name in files:
        with open(TARGET / name, encoding="utf-8") as fh:
            lines = [ln for ln in fh if not ln.startswith("#")]
        for r in csv.DictReader(lines, delimiter="\t"):
            if r["kind"] == "nomenclator" and r["grade"] == "glossed":
                rows.append((num(r["code"]), r["code"], r["value"], name != "key.tsv"))
    return sorted(rows)


def open_codes():
    text = (TARGET / "decode_r4339.txt").read_text(encoding="utf-8")
    found = {}
    for c in re.findall(r"\[\?(\d{3,4}(?: 1/2)?)\]", text):
        found[c] = found.get(c, 0) + 1
    return sorted(found.items(), key=lambda kv: num(kv[0]))


def bound(code_value: float, rows):
    lo = [r for r in rows if r[0] < code_value and HEADWORD[r[1]][0]]
    hi = [r for r in rows if r[0] > code_value and HEADWORD[r[1]][0]]
    skipped = [r[1] for r in rows if HEADWORD[r[1]][0] is None
               and (lo[-1][0] if lo else 0) < r[0] < (hi[0][0] if hi else 1e9)]
    return (lo[-1] if lo else None), (hi[0] if hi else None), skipped


def fmt(row):
    if row is None:
        return "(none)"
    return f"`{row[1]}` {row[2]} ({HEADWORD[row[1]][0]})"


def build() -> str:
    rows = anchors(True)
    old = anchors(False)
    out = ["# Alphabetical bounds for the open number codes of R4339", "",
           "Made by `scripts/bounds_open_codes.py` from `key.tsv`, `key_additions_r4340_f32r.tsv` and",
           "`decode_r4339.txt` (6 Dec 2026). **These are ranges, not values.** Nothing here is entered in the",
           "decode or the reading; every code below stays open.", "",
           "## 1. Does the number order follow German headwords?", ""]
    missing = [r[1] for r in rows if r[1] not in HEADWORD]
    if missing:
        raise SystemExit(f"no HEADWORD entry for {missing}")
    used = [r for r in rows if HEADWORD[r[1]][0]]
    breaks = [(a, b) for a, b in zip(used, used[1:])
              if sortkey(HEADWORD[a[1]][0]) > sortkey(HEADWORD[b[1]][0])]
    cog = [r for r in used if HEADWORD[r[1]][1]]
    cognate = len(cog)
    cog_breaks = [(a, b) for a, b in zip(cog, cog[1:])
                  if sortkey(HEADWORD[a[1]][0]) > sortkey(HEADWORD[b[1]][0])]
    out += [f"- Glossed number codes: {len(rows)} ({len(old)} in `key.tsv`, {len(rows) - len(old)} added from R4340 f. 32r).",
            f"- **The test that counts:** {cognate} glosses are the plain cognate of a German word (Biskopen = Bischof,",
            "  Holsten = Holstein), so their headword is not a choice. Order breaks among these",
            f"  {cognate} (u/v and i/j counted as one letter): {len(cog_breaks)}."]
    for a, b in cog_breaks:
        out.append(f"  - `{a[1]}` {HEADWORD[a[1]][0]} stands before `{b[1]}` {HEADWORD[b[1]][0]}")
    out += [f"- {len(used) - cognate} more are given the usual German word of the same meaning (for example Drottningen =",
            "  Koenigin, uthan = ohne, orsaker = Ursachen filed as Vrsachen). These words were chosen knowing where",
            "  the code stands, so their fitting the order is weaker evidence. Order breaks among all",
            f"  {len(used)}: {len(breaks)}."]
    for a, b in breaks:
        out.append(f"  - `{a[1]}` {HEADWORD[a[1]][0]} stands before `{b[1]}` {HEADWORD[b[1]][0]}")
    out.append(f"- {len(rows) - len(used)} codes are given no headword and are not used as bounds (for `1643` a first choice,")
    out.append("  Gnaden, broke the order against `1648` Gnade and was withdrawn; the code is 1640 on the scan, 8 Dec 2026,")
    out.append("  and Gnaden then fits, but the bounds are left as computed):")
    for r in rows:
        if HEADWORD[r[1]][0] is None:
            out.append(f"  - `{r[1]}`: {NO_HEADWORD_NOTE[r[1]]}")
    out += ["", "So the order holds for every gloss whose German headword is not in doubt, with one clear exception",
            "(`3319`). The headwords are inferred from the glosses, not seen in a key; the bounds below are no",
            "stronger than that.",
            "", "## 2. The open number codes of R4339, each between its nearest glossed neighbours", "",
            "| open code | times | neighbour below | neighbour above | narrowed on 6 Dec 2026 |", "|---|---|---|---|---|"]
    n_changed = 0
    for code, times in open_codes():
        lo, hi, skipped = bound(num(code), rows)
        lo0, hi0, _ = bound(num(code), old)
        changed = (lo, hi) != (lo0, hi0)
        n_changed += changed
        note = "yes" if changed else ""
        if skipped:
            note = (note + "; " if note else "") + "no-headword code in the span: " + ", ".join(f"`{s}`" for s in skipped)
        out.append(f"| `{code}` | {times} | {fmt(lo)} | {fmt(hi)} | {note} |")
    codes = open_codes()
    out += ["", f"{len(codes)} open number codes, {sum(t for _, t in codes)} occurrences; {n_changed} have a closer neighbour",
            "through the codes glossed on R4340 f. 32r. The letter signs `O.`, `Oo.`, `q.`, `r.`, `b.7.`, the",
            "two-digit code `55` (and the `18` of the trailing run on P3_L12) are outside the numbered word list and",
            "are not bounded here.", ""]
    return "\n".join(out)


def main() -> int:
    text = build()
    if "--write" in sys.argv:
        OUT.write_text(text, encoding="utf-8")
        print(f"wrote {OUT.name}")
    elif "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("bounds_open_codes.md is up to date" if ok else "bounds_open_codes.md differs")
        return 0 if ok else 1
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
