"""Key tables for the LJS 51 cipher write-ups, and the data of the sign master list page.

    python tools/ljs51_key_tables.py

1. docs/ljs51-signs/catalogue.json: the reviewed sign catalogue (targets/ljs51corpus/sign_catalogue.json, built by
   tools/ljs51_token_catalogue.py with the corrections of sign_relabels.json) in compact form for
   docs/ljs51-signs/index.html, the master list of every snippet grouped by chain and sign.
2. In every docs/ljs51-cipher-<id>.html, a "Key" section (between the markers ljs51-key:start / ljs51-key:end,
   before Sources): one row per sign of that cipher's alphabet with up to three of its snippets, the Arabic letter
   the key gives it, how often it occurs, and a link to all its snippets in the master list. Glyphs are drawn from
   the 3D viewer's sprites (docs/ljs51-book/glyphs/), so no new images are written.
tools/build_ljs51_writeups.py calls key_section() when it renders a page, so a regenerated page keeps its table.
"""
import json, re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CORPUS = ROOT / "targets" / "ljs51corpus"
START, END = "<!-- ljs51-key:start -->", "<!-- ljs51-key:end -->"
_cache = {}


def _data():
    if not _cache:
        _cache["cat"] = json.loads((CORPUS / "sign_catalogue.json").read_text(encoding="utf-8"))["chains"]
        _cache["signs"] = json.loads((DOCS / "ljs51-book" / "signs.json").read_text(encoding="utf-8"))
    return _cache["cat"], _cache["signs"]


def _tile(signs, image, line, k):
    rows = signs.get(image, [])
    i = 0
    for row in rows:
        if row[0] == line:
            return i + k
        i += len(row[3])
    return None


def _labkey(lab):
    m = re.match(r"([A-Za-z]*)(\d*)(.*)", lab)
    return (m.group(1), int(m.group(2) or 0), m.group(3))


def glyph(image, tile, px=34, prefix=""):
    s = px / 32
    x, y = -(tile % 16) * 32 * s, -(tile // 16) * 32 * s
    return (f'<span class="kt-g" style="background-image:url({prefix}ljs51-book/glyphs/{image}.jpg);'
            f'background-position:{x:.1f}px {y:.1f}px;background-size:{16 * 32 * s:.1f}px auto;width:{px}px;height:{px}px"></span>')


def key_section(chain, num="03", trees=False):
    """The Key section of one cipher's write-up, or '' when the catalogue has no signs for it. trees=True: the
    tree-script page's sub-section (an h3 inside its section 04, every tree by letter)."""
    cat, signs = _data()
    labs = cat.get(chain)
    if not labs:
        return ""
    rows = []
    total = 0
    for lab in sorted(labs, key=_labkey):
        v = labs[lab]
        total += v["count"]
        letters = {k: n for k, n in v["letters"].items() if k not in (None, "None", "null")}
        letter = " / ".join(sorted(letters, key=lambda k: -letters[k])) if letters else "—"
        ex = sorted(v["instances"], key=lambda i: (i["how"] != "exact", i["image"], i["line"], i["k"]))[:3]
        cells = "".join(glyph(i["image"], t) for i in ex if (t := _tile(signs, i["image"], i["line"], i["k"])) is not None)
        href = f'ljs51-signs/index.html#{escape(chain)}/{escape(lab)}'
        rows.append(f'<tr><td class="kt-l">{escape(lab)}</td><td>{cells}</td><td class="kt-a" lang="ar">{escape(letter)}</td>'
                    f'<td class="kt-n"><a href="{href}">{v["count"]}</a></td></tr>')
    doubtful = any(i["how"] == "doubtful" for v in labs.values() for i in v["instances"])
    note = (" Its own record finds this key inconsistent, so the letters are doubtful." if doubtful and chain == "22v.9" else "")
    head = (f'<h3 id="key">Every tree, by letter</h3>' if trees else f'<h2 id="key"><span class="num">{num}</span> Key</h2>')
    intro = (f"""<p>All {total} trees of f. 63v, cut one by one from Penn&rsquo;s master image (the trees of a word share one ground line,
so each tree was found from its trunk and the red letter over it) and grouped by the letter of the compiler&rsquo;s plaintext they stand for,
in reading order. Trees of one letter should share one branch count; the <a href="ljs51-signs/index.html#63v.trees">master list of all signs</a>
shows every tree large enough to compare, and the number links there.</p>""" if trees else
             f"""<p>The signs of this cipher&rsquo;s alphabet, with the Arabic letter each stands for in the key rebuilt from the compiler&rsquo;s plaintext
({len(labs)} signs, {total} occurrences placed on the page). The key was read by eye and then checked sign by sign in the
<a href="ljs51-signs/index.html#{escape(chain)}">master list of all signs</a>, where every occurrence can be seen; the number links there.{note}</p>""")
    return f"""{START}
{head}
<style>.kt{{border-collapse:collapse;margin:.6rem 0 1rem}}.kt th,.kt td{{padding:3px 12px 3px 0;border-bottom:1px solid var(--rule,#ddd);text-align:left;vertical-align:middle}}
.kt-g{{display:inline-block;margin-right:4px;border-radius:3px;background-color:#fff;background-repeat:no-repeat;vertical-align:middle}}
.kt-a{{font:1.35rem/1 "Amiri","Noto Naskh Arabic","Traditional Arabic",serif}}.kt-l,.kt-n{{font-family:var(--mono,monospace);font-size:.85rem}}</style>
{intro}
<table class="kt"><thead><tr><th>{'Tree' if trees else 'Sign'}</th><th>On the page</th><th>Letter</th><th>Times</th></tr></thead><tbody>
{''.join(rows)}
</tbody></table>
{END}"""


def inject(path, chain):
    text = path.read_text(encoding="utf-8")
    block = key_section(chain)
    text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", text, flags=re.S)
    if not block:
        path.write_text(text, encoding="utf-8", newline="\n")
        return False
    m = re.search(r'<h2[^>]*>\s*<span class="num">\d+</span>\s*Sources</h2>', text)
    if not m:
        return False
    sources = re.sub(r'<span class="num">\d+</span>', '<span class="num">04</span>', m.group(0))
    text = text[:m.start()] + block + "\n" + sources + text[m.end():]
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


def write_catalogue():
    cat, _ = _data()
    pages = json.loads((DOCS / "ljs51-book" / "pages.json").read_text(encoding="utf-8"))
    out = {"note": "Every lettered cipher-sign snippet of Penn LJS 51 by chain and sign (reviewed). Instances: [image, line, k from the right, letter, how placed].",
           "chains": {}}
    for chain in sorted(cat, key=lambda c: [(0, int(p)) if p.isdigit() else (1, p) for p in re.split(r"(\d+)", c)]):
        out["chains"][chain] = {lab: [[i["image"], i["line"], i["k"], i["letter"], i["how"]] for i in v["instances"]]
                                for lab, v in sorted(cat[chain].items(), key=lambda kv: _labkey(kv[0]))}
    d = DOCS / "ljs51-signs"
    d.mkdir(exist_ok=True)
    (d / "catalogue.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    return len(out["chains"])


def main():
    n = write_catalogue()
    done = skipped = 0
    for path in sorted(DOCS.glob("ljs51-cipher-*.html")):
        text = path.read_text(encoding="utf-8")
        m = re.search(r'Penn LJS 51 · Cipher ([^<]+)</p>', text)
        if not m:
            skipped += 1; continue
        chain = m.group(1).strip().replace("&#x27;", "'")
        if inject(path, chain):
            done += 1
        else:
            skipped += 1
    # the tree script has its own write-up: every tree by letter at the end of its section 04
    tp = DOCS / "ljs51-tree-script.html"
    if tp.exists():
        text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", tp.read_text(encoding="utf-8"), flags=re.S)
        block = key_section("63v.trees", trees=True)
        m = re.search(r'<h2 id="compiler"', text)
        if block and m:
            text = text[:m.start()] + block + "\n" + text[m.start():]
            done += 1
        tp.write_text(text, encoding="utf-8", newline="\n")
    print(f"catalogue: {n} chains; key tables on {done} write-ups, {skipped} without signs in the catalogue")


if __name__ == "__main__":
    main()
