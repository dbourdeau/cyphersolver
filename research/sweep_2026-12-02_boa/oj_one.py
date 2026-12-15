"""python oj_one.py <node id> ... : fetch item page + PDF for Open Jerusalem nodes, render pages to PNG, print description."""
import json, os, re, subprocess, sys, time, html
import pymupdf
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
B = "https://archives.openjerusalem.org"
nodes = {n["id"]: n for n in json.load(open("raw/a4.html", encoding="utf8"))["nodes"]}
os.makedirs("raw/oj_pdf", exist_ok=True); os.makedirs("raw/oj_items", exist_ok=True)
for i in sys.argv[1:]:
    n = nodes[i]; f = f"raw/oj_items/{i}.html"
    if not os.path.exists(f):
        subprocess.run(["curl", "-s", "-m", "60", "-A", UA, B + n["a_attr"]["href"], "-o", f]); time.sleep(2.5)
    h = open(f, encoding="utf8", errors="replace").read()
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))
    k = t.find("Scope and content"); ref = re.search(r"TR-BOA/DH-ŞFR/([\d-]+)", t)
    print(i, ref.group(0) if ref else "?", "|", t[k:k + 500])
    m = re.search(r'href="(/uploads/r/[^"]+\.pdf)"', h)
    if not m: print("  no pdf"); continue
    p = f"raw/oj_pdf/{ref.group(1)}.pdf"
    if not os.path.exists(p):
        subprocess.run(["curl", "-s", "-m", "120", "-A", UA, B + m.group(1), "-o", p]); time.sleep(2.5)
    d = pymupdf.open(p)
    for j, pg in enumerate(d):
        pg.get_pixmap(dpi=int(os.environ.get("DPI", "60"))).save(f"raw/oj_pdf/{ref.group(1)}_{j}.png")
    print("  pages", len(d))
