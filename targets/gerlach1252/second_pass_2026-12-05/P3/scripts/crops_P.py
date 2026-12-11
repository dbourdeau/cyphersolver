"""crops_P.py <P folder>: CROPS_<P>.tsv = every image file under crops/ (crop_*.png, sheets s_*.jpg, check strips) with sha256, bytes, scan and
IIIF region (x,y,w,h on the full-size scan; from crops/regions.tsv for sign crops; sheets and strips are composites, region '-'),
and whether IMAGE_CHECK_<P>.tsv cites it. Also re-hashes the scans in img/ against FETCH_LOG.txt."""
import sys, os, hashlib, json, re
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
reg = {}
if os.path.exists(f"{W}/crops/regions.tsv"):
    for l in open(f"{W}/crops/regions.tsv"):
        f = l.rstrip("\n").split("\t")
        if len(f) == 3: reg[os.path.basename(f[0])] = (f[1], f[2])
cited = set()
for l in open(f"{W}/IMAGE_CHECK_{P}.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 8: cited |= set(x for x in f[8].split(";") if x)
rows = []
for fn in sorted(os.listdir(f"{W}/crops")):
    if not fn.endswith((".png", ".jpg")): continue
    b = open(f"{W}/crops/{fn}", "rb").read(); s, r = reg.get(fn, ("-", "-"))
    url = f"https://iiif.wellcomecollection.org/image/b19695561_{s}.jp2/{r}/full/0/default.jpg" if s != "-" else "-"
    rows.append([fn, hashlib.sha256(b).hexdigest(), str(len(b)), s, r, url, "yes" if fn in cited else ""])
open(f"{W}/CROPS_{P}.tsv", "w").write("file\tsha256\tbytes\tscan\tregion_xywh\tiiif_region_url\tcited_in_IMAGE_CHECK\n" + "\n".join("\t".join(x) for x in rows) + "\n")
log = open(f"{W}/FETCH_LOG.txt").read(); ok = bad = 0
for fn in sorted(os.listdir(f"{W}/img")):
    h = hashlib.sha256(open(f"{W}/img/{fn}", "rb").read()).hexdigest()
    if f"sha256={h}" in log: ok += 1
    else: bad += 1
miss = [c for c in cited if c not in {r[0] for r in rows}]
print(len(rows), "image files;", sum(1 for r in rows if r[6]), "cited;", "cited but missing:", miss, "; scans equal to FETCH_LOG:", ok, "unequal:", bad)
