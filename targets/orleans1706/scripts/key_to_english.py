"""Writes key.tsv (English labels) from alignment/KEY-PARTIELLE.tsv (the raw output of alignment/scripts/key_post.py).
Only the header and the 'marque' labels are translated; the five data columns are copied unchanged.
Usage (from the target folder):  python3 -I -B scripts/key_to_english.py alignment/KEY-PARTIELLE.tsv key.tsv "<letters of the document, e.g. L1-L16>"
"""
import sys, re
src, dst, span = sys.argv[1], sys.argv[2], sys.argv[3]
rows = [l.rstrip("\n") for l in open(src, encoding="utf-8")]
assert rows[0].startswith("#") and rows[1].startswith("nombre\tsegment\teffectif_appui\toccurrences\tsecond_segment\tmarque")
def mark(m):
    if m == "stable": return "stable"
    if m == "fragile(1 occurrence)": return "fragile (1 occurrence)"
    g = re.fullmatch(r"ambigu\(2e segment: (.*)\)", m)
    if g: return "ambiguous (2nd segment: %s)" % g.group(1)
    raise SystemExit("unknown mark: " + m)
out = ["# PARTIAL KEY, NOT VALIDATED. Post hoc, not measured: segments deduced from the line-by-line alignment of numbers and period clear text on %s;" % span,
       "# no pair number-by-number is given by the document; the clear text is by the same hand as the numbers. A segment is a hypothesis about the alignment, not a reading.",
       "# Segments are in normalised spelling (v for u, i for j, no accents, no spaces). Raw output of the script: alignment/KEY-PARTIELLE.tsv (French labels).",
       "# Columns: number; segment; support = occurrences aligned to this segment; occurrences = occurrences of the number (jokers excluded);",
       "# second_segment = the competing segment, if any; mark = stable (>= 2 occurrences, one segment) / fragile (1 occurrence) / ambiguous (a competing segment).",
       "number\tsegment\tsupport\toccurrences\tsecond_segment\tmark"]
for l in rows[2:]:
    c = l.split("\t"); assert len(c) == 6, l
    out.append("\t".join(c[:5] + [mark(c[5])]))
open(dst, "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(rows) - 2, "rows written to", dst)
