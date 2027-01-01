#!/usr/bin/env python3
"""R5442 recount for the completion package (Brice #5599, point 2).

Inputs (packet files, unmodified):
  ../received_cloude_2026-12-31/R5442_granskning/1_avskrift_last.txt   (filed transcription)
  ../received_cloude_2026-12-31/R5442_granskning/4_position_for_position.tsv

Method:
  * Word groups are segmented from the transcription: a group is a maximal run of
    cipher signs on one line, bounded by cleartext islands {..}, struck blocks [..],
    gaps of 2+ spaces, the fold marker |, or the line end. Signs joined by ~ count
    as separate signs. A trailing ? on a sign is its uncertainty flag, not a sign.
  * The sign stream is aligned, in order, against the position TSV (565 rows);
    every label must match, otherwise the script stops and reports.
  * Marked positions (letter differs from the key, or a sheet-deviation place):
    the 18 positions where lasning != varde_v1, plus OR (07:9) and i^z (18:25)
    where the reading follows the key against the sheet, plus o^m (02:8) where
    the independent check pairs the sign under b on the sheet against l in the key.
  * A "letter group" is a group containing at least one bokstav-class position.
"""
import csv, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "received_cloude_2026-12-31" / "R5442_granskning"
rows = list(csv.DictReader(open(BASE / "4_position_for_position.tsv", encoding="utf-8"), delimiter="\t"))
assert len(rows) == 565, len(rows)

# ---- parse the transcription into groups of signs -------------------------
text = open(BASE / "1_avskrift_last.txt", encoding="utf-8").read()
trans = text.split("TRANSKRIPTION", 1)[1]
groups = []          # list of (line, [sign, ...])
for line in trans.splitlines():
    m = re.match(r"^(\d+)\|\s(.*)$", line)
    if not m:
        continue
    lineno, content = m.group(1), m.group(2)
    if lineno in ("00", "01"):
        continue
    # cleartext islands and struck blocks are boundaries, never cipher groups
    content = re.sub(r"\{[^}]*\}", "\x00", content)
    content = re.sub(r"\[[^\]]*\]", "\x00", content)
    content = content.replace("|", "\x00")
    for chunk in content.split("\x00"):
        for grp in re.split(r"\s{2,}", chunk):
            signs = []
            for tok in grp.split():
                for s in tok.split("~"):
                    s = s.strip()
                    if not s:
                        continue
                    s = s.rstrip("?")
                    if s:
                        signs.append(s)
            if signs:
                groups.append((lineno, signs))

flat = [s for _, ss in groups for s in ss]
print(f"transcription signs parsed: {len(flat)}  (TSV rows: {len(rows)})")
bad = [(i, flat[i], rows[i]["tecken"]) for i in range(min(len(flat), len(rows))) if flat[i] != rows[i]["tecken"]]
if len(flat) != len(rows) or bad:
    print("ALIGNMENT FAILURE:", bad[:10]); sys.exit(1)
print("alignment: all 565 labels match the TSV, in order")

# ---- marked positions ------------------------------------------------------
marked = {}
for r in rows:
    key = (r["rad"], int(r["nr_pa_raden"]))
    if r["lasning"] != r["varde_v1"]:
        marked[key] = f"reading {r['lasning']} against key {r['varde_v1']} (sign {r['tecken']})"
marked[("07", 9)]  = "OR: reading e follows the key; the sheet gives f"
marked[("18", 25)] = "i^z: reading i follows the key; the sheet gives o"
marked[("02", 8)]  = "o^m: reading l follows the key and the packet's pairing; the independent check pairs the sign under b on the sheet"
print(f"marked positions: {len(marked)}")

# ---- assign rows to groups and count ---------------------------------------
idx = 0
ginfo = []
for lineno, signs in groups:
    grows = rows[idx: idx + len(signs)]; idx += len(signs)
    letters = [r for r in grows if r["klass"] == "bokstav"]
    gmarked = [r for r in grows if (r["rad"], int(r["nr_pa_raden"])) in marked]
    sheet_given = all(r["lasning"] == r["varde_bladet"] for r in letters)  # packet sheet column
    ginfo.append(dict(line=lineno, signs=signs, rows=grows, letters=letters,
                      marked=gmarked, sheet_given=sheet_given,
                      reading="".join(r["lasning"] for r in grows)))

letter_groups = [g for g in ginfo if g["letters"]]
fully_unmarked = [g for g in letter_groups if not g["marked"]]
with_marked = [g for g in letter_groups if g["marked"]]
unread = [g for g in letter_groups if any(not r["lasning"].strip() for r in g["letters"])]
nonletter = [g for g in ginfo if not g["letters"]]
sg = [g for g in letter_groups if g["sheet_given"]]

print(f"\nword groups total (transcription segmentation): {len(ginfo)}")
print(f"letter groups: {len(letter_groups)}")
print(f"  fully unmarked: {len(fully_unmarked)}")
print(f"  containing a marked letter: {len(with_marked)}")
print(f"  unread (a letter position without a reading): {len(unread)}")
print(f"non-letter groups (name/word signs or nulls only): {len(nonletter)}")
print(f"letter groups fully sheet-given (packet's sheet column): {len(sg)}")
n = len(letter_groups)
print(f"\nread share, unmarked words only: {len(fully_unmarked)}/{n} = {100*len(fully_unmarked)/n:.1f}%")
print(f"share fully sheet-given (packet column): {len(sg)}/{n} = {100*len(sg)/n:.1f}%")

print("\nmarked positions, with their word group (reading letters):")
for (ln, pos), why in sorted(marked.items()):
    for g in ginfo:
        for j, r in enumerate(g["rows"]):
            if r["rad"] == ln and int(r["nr_pa_raden"]) == pos:
                print(f"  L{ln}:{pos} sign {r['tecken']:4s} group '{g['reading']}' letter {j+1} of {len(g['rows'])}  -- {why}")
print("\ngroups containing a marked letter:")
for g in with_marked:
    ms = ", ".join(f"{r['tecken']}@{r['rad']}:{r['nr_pa_raden']}" for r in g["marked"])
    print(f"  L{g['line']} '{g['reading']}'  [{ms}]")

# supplementary variants (same alignment, same groups)
key_only_marked = {k: v for k, v in marked.items() if k not in {("07", 9), ("18", 25), ("02", 8)}}
ko = [g for g in letter_groups if not any((r["rad"], int(r["nr_pa_raden"])) in key_only_marked for r in g["rows"])]
def indep_sheet(r):
    if r["tecken"] == "o^m":
        return "b"          # independent pairing: ring with macron stands under b
    return r["varde_bladet"]
sgi = [g for g in letter_groups if all(r["lasning"] == indep_sheet(r) for r in g["letters"])]
print(f"\nsupplementary: fully unmarked if only key deviations are marked: {len(ko)}/{n} = {100*len(ko)/n:.1f}%")
print(f"supplementary: letter groups fully sheet-given, independent pairing (o^m under b): {len(sgi)}/{n} = {100*len(sgi)/n:.1f}%")
