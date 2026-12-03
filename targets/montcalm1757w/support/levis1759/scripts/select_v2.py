"""Select the Levis 1759 additions to code W from the graded alignment.

Usage: python3 -I select_v2.py GRADED.tsv OUTDIR
Keeps every group graded 'single witness' or 'several witnesses' by grade_w2.py, except three whose anchored
span covers several words (rejected on review, 3 Dec 2026): 240 'troupesethabit', 291 'xfrancoiscomm',
343 'ssuperieurs'. Writes OUTDIR/W_v2_additions.tsv and OUTDIR/W_v2_unsettled.tsv.
"""
import sys
REJECT = {"240", "291", "343"}
graded, outd = sys.argv[1], sys.argv[2]
lines = list(open(graded, encoding="utf-8"))
add = open(f"{outd}/W_v2_additions.tsv", "w", encoding="utf-8", newline="")
add.write("group\tvalue\tgrade\twitness\tevidence (position in Levis 10 Nov 1759 copy: gloss left|aligned|right;"
          " * = both neighbours are 1757 values matching the gloss)\n")
uns = open(f"{outd}/W_v2_unsettled.tsv", "w", encoding="utf-8", newline="")
uns.write(lines[0])
for line in lines[1:]:
    p = line.rstrip("\n").split("\t")
    if not p[2].startswith("unsettled") and p[0] not in REJECT:
        add.write(f"{p[0]}\t{p[1]}\t{p[2]}\tLevis-1759-11-10\t{p[6]}\n")
    else:
        if p[0] in REJECT:
            p[1], p[2] = "", "unsettled (rejected on review: aligned span covers several words)"
        uns.write("\t".join(p) + "\n")
