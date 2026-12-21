"""Build a small join between the published indices. No new historical claims."""
import json
import re
from collections import defaultdict
from html import unescape
from pathlib import Path


def build(root, n_writeups=0):
    def read(name):
        return (root / name).read_text(encoding="utf-8")
    def load(name):
        return json.loads(read(name))

    snippets = load("iceberg-snips.json")
    routes = defaultdict(set)
    for row in load("atlas.json")["letters"]:
        routes[row["slug"]].update(filter(None, (row.get("from"), row.get("to"))))
    authors = {}
    for tag, slug in re.findall(r'<li ([^>]*data-by="[^"]*"[^>]*)>\s*<a href="([^"]+)\.html"', read("writeups.html")):
        authors[slug] = re.search(r'data-by="([^"]*)"', tag)[1].split()
    names = {}
    for path in (root / "people").glob("*.html"):
        title = re.search(r"<h1[^>]*>(.*?)</h1>", read(path), re.S)
        if title:
            names[path.stem] = unescape(re.sub("<[^>]+>", "", title[1])).strip()
    art = {k: v[0] for k, v in snippets.items() if v and v[0] and (root / v[0]).is_file()}
    lines = {load(p)["image"]: p.name for p in (root / "zoom").glob("*.json")}
    pages = {}
    for p in load("pages.json"):
        key = p["slug"]
        path = root / (key + ".html")
        if not path.is_file():
            continue
        html = read(path)
        lead = re.search(r'class="op-fig"[^>]*>\s*<img [^>]*src="([^"]+)"', html)
        if lead:
            file = lead[1]
            thumb = "thumbs/" + Path(file).stem + "-480.webp"
            art.setdefault(key, thumb if (root / thumb).is_file() else file)
        # The fractional part orders documents within the year.
        item = {"y": int(p["y"] or 0), "title": p["label"], "method": p.get("m")}
        item["by"] = authors.get(key)
        item["places"] = sorted(routes[key])
        item["people"] = [q["name"] for q in p.get("people", [])]
        item["lines"] = next((f for image, f in lines.items() if 'src="' + image + '"' in html), None)
        pages[key] = {k: v for k, v in item.items() if v}
    cat = json.loads(read("catalogue-data.js").split("=", 1)[1].strip().rstrip(";"))
    archives = {}
    classes = {}
    for e in cat["entries"]:
        path = e.get("h") or f"solve/{e['id']}.html"
        key = path.split("#")[0].removesuffix(".html")
        if e.get("g") and (root / e["g"][0]).is_file():
            art[key] = e["g"][0]
        if e.get("c"):
            classes[key] = e["c"]
        if e.get("r"):
            archives[key] = e["r"]
    data = dict(writeups=n_writeups, art=art, pages=pages, names=names, archives=archives, classes=classes,
                labels={k: v[0] for k, v in cat["arch"].items()})
    (root / "exhibit/collection.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True), encoding="utf-8")


if __name__ == "__main__":
    build(Path(__file__).resolve().parent)
