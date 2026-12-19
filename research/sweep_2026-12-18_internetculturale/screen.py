"""Screen raw/hits.json: flatten each detail record, print the cipher-word contexts, drop numeral noise.

    python -I -X utf8 screen.py [--all] > raw/screen.txt
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
db = json.load(open(os.environ.get("MANUS_HITS", os.path.join(HERE, "raw", "hits.json")), encoding="utf8"))
KEY = re.compile(r"(de|di|dis)?ciff?e?r[aeio]\w*|zif+[ear]\w*|contras+egn\w*|gergo|crittogr\w*|nomenclat\w*|cifrist\w*", re.I)
NOISE = re.compile(r"cifr[ae] (arab|roman|a matita|in alto|nell|sul|del margine|di richiamo|numer)|cartulazione|numerazione|"
                   r"paginazione|segnatura|in cifre arabe|in cifre romane|data in cifre|anno in cifre", re.I)
YEAR = re.compile(r"\b(1[0-9]{3})\b")


def flat(o, out):
    if isinstance(o, dict):
        for v in o.values():
            flat(v, out)
    elif isinstance(o, list):
        for v in o:
            flat(v, out)
    elif isinstance(o, str) and len(o) > 2 and not o.startswith("http") and o not in ("table-title", "table-text-html"):
        out.append(re.sub(r"<[^>]+>", " ", html.unescape(o)))
    return out


def main(show_all):
    rows = []
    for k, h in db["hits"].items():
        txt = " | ".join(dict.fromkeys(flat(h.get("detail", {}), [])))
        ctx = []
        for m in KEY.finditer(txt):
            a, b = max(0, m.start() - 110), min(len(txt), m.end() + 110)
            s = txt[a:b]
            if NOISE.search(s) and not show_all:
                continue
            ctx.append(s.replace("\n", " "))
        years = [int(y) for y in YEAR.findall(h.get("info") or "") + YEAR.findall(h.get("title") or "")]
        y = min(years) if years else None
        if ctx or show_all:
            rows.append((y or 9999, k, h, ctx))
    for y, k, h, ctx in sorted(rows, key=lambda r: r[0]):
        print(f"### {k} [{y}] {h['title']} :: {h.get('info')} :: q={h['queries']}")
        for c in ctx[:4]:
            print("    -", c[:260])
    print("records with context:", len(rows), file=sys.stderr)


if __name__ == "__main__":
    main("--all" in sys.argv)
