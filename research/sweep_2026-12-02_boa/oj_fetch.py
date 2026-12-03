"""Fetch every item page of the Open Jerusalem copy of BOA DH.SFR (420 items) and extract the description.
Listing: /index.php/classified-correspondence-office/informationobject/fullWidthTreeView (JSON; browse?query= is 403)."""
import json, os, re, subprocess, time, html, sys
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
B = "https://archives.openjerusalem.org"
os.makedirs("raw/oj_items", exist_ok=True)
nodes = json.load(open("raw/a4.html", encoding="utf8"))["nodes"]
out = []
for i, n in enumerate(nodes):
    slug = n["a_attr"]["href"].split("/")[-1]
    f = f"raw/oj_items/{n['id']}.html"
    if not os.path.exists(f) or os.path.getsize(f) < 2000:
        for attempt in range(4):
            subprocess.run(["curl", "-s", "-m", "60", "-A", UA, B + "/index.php/" + slug, "-o", f])
            time.sleep(2.5 + 20 * attempt)
            if os.path.exists(f) and os.path.getsize(f) > 2000:
                break
    if not os.path.exists(f):
        out.append({"id": n["id"], "title": n["text"], "url": B + "/index.php/" + slug, "error": "not fetched"})
        continue
    h = open(f, encoding="utf8", errors="replace").read()
    def field(label):
        m = re.search(r"<h3[^>]*>\s*" + label + r"\s*</h3>\s*<div[^>]*>(.*?)</div>", h, re.S)
        return html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).strip() if m else ""
    pdf = re.search(r'href="(/uploads/r/[^"]+\.pdf)"', h)
    out.append({"id": n["id"], "title": n["text"], "url": B + "/index.php/" + slug,
                "reference": field("Reference code"), "date": field(r"Date\(s\)"),
                "extent": field("Extent and medium"), "scope": field("Scope and content"),
                "language": field("Language of material"), "pdf": B + pdf.group(1) if pdf else ""})
    if i % 20 == 0:
        json.dump(out, open("oj_items.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
        print(i, flush=True)
json.dump(out, open("oj_items.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("done", len(out))
