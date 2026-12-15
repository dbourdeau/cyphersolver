"""dedupe.py <set>... : writes <set>/unique.tsv (unit, page, imgid) for the first occurrence of each IIIF image id, and <set>/dups.tsv (dup unit/page -> first unit/page)."""
import sys, json, os
for d in sys.argv[1:]:
    res = json.load(open(os.path.join(d, "res.json"), encoding="utf8"))
    first = {}; uniq = []; dups = []; total = 0
    for u in sorted(res):
        for i, c in enumerate(res[u].get("canvases", [])):
            total += 1; pg = "p%03d.jpg" % (i + 1); k = c["img"]
            if k in first: dups.append((u, pg, first[k][0], first[k][1]))
            else: first[k] = (u, pg); uniq.append((u, pg, k))
    open(os.path.join(d, "unique.tsv"), "w").write("".join("%s\t%s\t%s\n" % x for x in uniq))
    open(os.path.join(d, "dups.tsv"), "w").write("".join("%s\t%s\t%s\t%s\n" % x for x in dups))
    print(d, "canvases", total, "unique", len(uniq), "duplicates", len(dups))
