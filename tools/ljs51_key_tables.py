"""Key tables for the LJS 51 cipher write-ups, and the data of the sign master list page.

    python tools/ljs51_key_tables.py

1. docs/ljs51-signs/catalogue.json: the reviewed sign catalogue (targets/ljs51corpus/sign_catalogue.json, built by
   tools/ljs51_token_catalogue.py with the corrections of sign_relabels.json) in compact form for
   docs/ljs51-signs/index.html, the master list of every snippet grouped by chain and sign.
2. In every docs/ljs51-cipher-<id>.html, a "Key" section (between the markers ljs51-key:start / ljs51-key:end,
   before Sources): one row per sign of that cipher's alphabet with up to three of its snippets, the Arabic letter
   the key gives it, how often it occurs, and a link to all its snippets in the master list. Glyphs are drawn from
   the 3D viewer's sprites (docs/library/glyphs/), so no new images are written.
tools/build_ljs51_writeups.py calls key_section() when it renders a page, so a regenerated page keeps its table.
"""
import json, re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CORPUS = ROOT / "targets" / "ljs51corpus"
START, END = "<!-- ljs51-key:start -->", "<!-- ljs51-key:end -->"
# the tree script's branch rule (left/right), as on docs/ljs51-tree-script.html, and the trees read by eye
RULE = {"ا": "1/1", "ب": "2/1", "ج": "3/1", "د": "4/1", "ه": "1/2", "و": "2/2", "ز": "3/2", "ح": "1/3", "ط": "2/3", "ي": "3/3",
        "ك": "1/4", "ل": "2/4", "م": "3/4", "ن": "4/4", "س": "1/5", "ع": "2/5", "ف": "3/5", "ص": "4/5", "ق": "1/6", "ر": "2/6",
        "ش": "3/6", "ت": "4/6", "ث": "1/7", "خ": "2/7", "ذ": "3/7", "ض": "1/8", "ظ": "2/8", "غ": "3/8"}
_tg = Path(__file__).resolve().parents[1] / "targets" / "ljs51corpus" / "tree_glosses.json"
TREES = {t["n"]: t for t in json.loads(_tg.read_text(encoding="utf-8"))["trees"]} if _tg.exists() else {}
# pages that carry their own key figure in the write-up text (tools/build_ljs51_writeups.py PARTIAL_READ): no table added
NO_TABLE = {"1r.2"}
# companion ciphers written up on pages of their own (tools/build_ljs51_writeups.py EXISTING): page, and where the key
# came from, for the table's opening sentence
# signs re-sorted or added after the shapes were grouped across the book: no claim is made about other ciphers
NOT_COMPARED = {"30v.7": {"S6", "S10", "S15", "S20", "S21"}, "3v.12+49r.1": {"H5", "T1", "D1", "H1", "A2", "S6b", "S12"}}
# signs of a cipher that have no box in the sign list: said under the key table
UNBOXED = {"12v.11": " The cipher has 34 signs. Two (S1 at the end of line 12 and S13 on line 13) are not boxed in the list, so those two counts are one short.",
           "30v.7": " The cipher has 94 signs. Two on f. 4r, line 2 (S11 and S13), are not boxed in the list, so those two counts are one short.",
           "98v.10": " The cipher has 51 signs. The last two of line 11 (S12 and S13) are not boxed in the list, so those two counts are one short."}
COMPANIONS = {
    "106v.6": ("qaysarani1350.html", "the key recovered above (the compiler&rsquo;s solution is lost with the end of the "
                                     "volume; the transcription counts 89 signs, and the snippets place those that have a box in the sign list, checked "
                                     "against the scan on 2 Dec 2026; the lam-alif sign J, and Y D M at the start of line 2, have none yet)"),
    "48r.8": ("ljs51f48r.html", "the key recovered above"),
}
_cache = {}


def _data():
    if not _cache:
        _cache["cat"] = json.loads((CORPUS / "sign_catalogue.json").read_text(encoding="utf-8"))["chains"]
        _cache["signs"] = json.loads((DOCS / "library" / "signs.json").read_text(encoding="utf-8"))
        so = DOCS / "ljs51-signs" / "shape_of.json"     # sign -> its shape across ciphers (targets/ljs51corpus/shapes/page.py)
        _cache["shape"] = json.loads(so.read_text(encoding="utf-8"))["shapes"] if so.exists() else {}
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
    return (f'<span class="kt-g" style="background-image:url({prefix}library/glyphs/{image}.jpg);'
            f'background-position:{x:.1f}px {y:.1f}px;background-size:{16 * 32 * s:.1f}px auto;width:{px}px;height:{px}px"></span>')


def key_section(chain, num="03", trees=False, h3=None, source=None):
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
        extra = ""
        if trees:
            rule = RULE.get(lab.replace("tree ", ""), "")
            seen = [t for t in TREES.values() if "tree " + t.get("gloss", "") == lab]
            off = [t for t in seen if t.get("rule") != t.get("gloss")]
            counts = ", ".join(f"#{t['n']} {t['L']}/{t['R']}" for t in off)
            extra = (f'<td class="kt-n">{rule}</td><td class="kt-n">' + (f'{len(seen) - len(off)} fit' + (f"; differ: {counts}" if off else "")) + '</td>')
            ex = sorted(v["instances"], key=lambda i: (i["how"] != "exact", i["image"], i["line"], i["k"]))[:3]
            cells = "".join(glyph(i["image"], t, px=44) for i in ex if (t := _tile(signs, i["image"], i["line"], i["k"])) is not None)
        sh = _cache["shape"].get(f"{chain}/{lab}")
        shape = (f'<a href="ljs51-signs/shapes.html#shape-{sh[0]}" title="the same shape in {sh[1]} ciphers">{sh[0]}</a> '
                 f'<span class="kt-s">· {sh[1]} ciphers</span>' if sh else '<span class="kt-s">%s</span>' % ("not compared" if lab in NOT_COMPARED.get(chain, ()) else "own"))
        rows.append(f'<tr><td class="kt-l">{escape(lab)}</td><td>{cells}</td><td class="kt-a" lang="ar" translate="no">{escape(letter)}</td>'
                    f'{extra}<td class="kt-n"><a href="{href}">{v["count"]}</a></td>{"" if trees else f"<td class=kt-n>{shape}</td>"}</tr>')
    doubtful = any(i["how"] == "doubtful" for v in labs.values() for i in v["instances"])
    note = (" Its own record finds this key inconsistent, so the letters are doubtful." if doubtful and chain == "22v.9" else "")
    head = (f'<h3 id="key">Every tree, by its red gloss</h3>' if trees else
            f'<h3 id="key-{escape(chain)}">{h3}</h3>' if h3 else f'<h2 id="key"><span class="num">{num}</span> Key</h2>')
    nfit = sum(1 for t in TREES.values() if t.get("rule") == t.get("gloss"))
    intro = (f"""<p>All {total} trees of f. 63v, cut one by one from Penn&rsquo;s master image (the trees of a word share one ground line,
so each tree was found from its trunk and the red letter over it), grouped by the red letter written above each tree.
For every tree the branches were counted by eye, left and right of the trunk, and compared with the branch rule:
counted for this table, {nfit} of {len(TREES)} trees have exactly the branches their gloss calls for. The others are listed in the last column with
what was counted: the two ṣād trees and the damaged lām (#49) discussed above, and two trees counted as 3/2 under a rāʾ gloss (#68, whose gloss may
have lost its dot) and 3/5 under a nūn gloss (#69), which need a second look at the manuscript.
Where a gloss is lost or faded (#22, #26, #37, #66, #67) the tree is filed by its branches, which there agree with the compiler&rsquo;s plaintext.
The <a href="ljs51-signs/index.html#63v.trees">master list of all signs</a> shows every tree, and the number links there.</p>""" if trees else
             f"""<p>The signs of this cipher&rsquo;s alphabet, with the Arabic letter each stands for in {source or ('the key rebuilt from ' + ('the verse found outside the volume (solve_12v/REPORT.md)' if chain in ('12v.8', '12v.11') else 'the line in clear on f. 30v and the words it fixes (solve_30v/REPORT.md), which the compiler&rsquo;s solution on f. 4r confirms' if chain == '30v.7' else 'the signs alone, with S15 and S17 inferred (reading_98v.10.md)' if chain == '98v.10' else 'the compiler&rsquo;s plaintext'))}
({len(labs)} signs, {total} occurrences placed on the page). {'The signs were labelled by eye; every placed occurrence can be seen in the' if chain == '98v.10' else 'The key was read by eye and then checked sign by sign in the'}
<a href="ljs51-signs/index.html#{escape(chain)}">master list of all signs</a>{"" if chain == "98v.10" else ", where every occurrence can be seen"}; the number links there.
The last column gives the sign&rsquo;s shape across the whole book: the same drawn shape in other ciphers, whatever letter it stands for there
(<a href="ljs51-signs/shapes.html">the signs grouped by shape</a>); &ldquo;own&rdquo; means no other cipher draws it{"; &ldquo;not compared&rdquo; means the sign was added or sorted again later and has not been compared" if chain in NOT_COMPARED else ""}.{note}{UNBOXED.get(chain, "")}</p>""")
    return f"""{START}
{head}
<style>.kt{{border-collapse:collapse;margin:.6rem 0 1rem}}.kt th,.kt td{{padding:3px 12px 3px 0;border-bottom:1px solid var(--rule,#ddd);text-align:left;vertical-align:middle}}
.kt-g{{display:inline-block;margin-right:4px;border-radius:3px;background-color:#fff;background-repeat:no-repeat;vertical-align:middle}}
.kt-a{{font:1.35rem/1 "Amiri","Noto Naskh Arabic","Traditional Arabic",serif}}.kt-l,.kt-n{{font-family:var(--mono,monospace);font-size:.85rem}}.kt-s{{color:var(--muted,#777);font-size:.78rem}}</style>
{intro}
<table class="kt"><thead><tr><th>{'Gloss' if trees else 'Sign'}</th><th>On the page</th><th>Letter</th>{'<th>Rule (left/right)</th><th>Branches counted</th>' if trees else ''}<th>Times</th>{'' if trees else '<th>Shape</th>'}</tr></thead><tbody>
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
    pages = json.loads((DOCS / "library" / "pages.json").read_text(encoding="utf-8"))
    out = {"note": ("Every lettered cipher-sign snippet of Penn LJS 51 by chain and sign (reviewed). Instances: [image, line, k from the right, "
                    "letter, how placed]. trees: the 79 trees of f. 63v in reading order, [gloss, left branches, right branches, letter of the rule]."),
           "chains": {}, "rule": RULE,
           "trees": [[t["gloss"], t["L"], t["R"], t["rule"]] for _, t in sorted(TREES.items())]}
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
        m = re.search(r'Penn LJS 51 · [Cc]ipher ([^<·]+?)(?: ·[^<]*)?</p>', text)
        if not m:
            skipped += 1; continue
        chain = m.group(1).strip().replace("&#x27;", "'")
        if chain not in NO_TABLE and inject(path, chain):
            done += 1
        else:
            skipped += 1
    # the two companion ciphers have their own write-ups: the table closes their section 02 (how the key was recovered)
    for chain, (page, source) in COMPANIONS.items():
        cp = DOCS / page
        if not cp.exists():
            continue
        # idempotent: the block and the blank lines around it go, then come back as one blank line on each side
        text = re.sub(r"\n*" + re.escape(START) + r".*?" + re.escape(END) + r"\n*", "\n\n", cp.read_text(encoding="utf-8"), flags=re.S)
        block = key_section(chain, h3="Every sign, as drawn on the page", source=source)
        m = re.search(r'<h2 id="reading"', text)
        if block and m:
            text = text[:m.start()].rstrip("\n") + "\n\n" + block + "\n\n" + text[m.start():]
            done += 1
        cp.write_text(text, encoding="utf-8", newline="\n")
    # the tree script has its own write-up: every tree by letter closes its section 04 (the reading of the trees). The
    # letter-sign cipher of the same couplet (63v.1, lines 1-6; its own page redirects here) has section 05 to itself,
    # and its key closes that section, so the first key on the tree-script page is the tree key.
    tp = DOCS / "ljs51-tree-script.html"
    if tp.exists():
        text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", tp.read_text(encoding="utf-8"), flags=re.S)
        placed = 0
        for block, before in ((key_section("63v.trees", trees=True), r'<h2 id="letter-sign-cipher"'),
                              (key_section("63v.1", h3="The letter-sign cipher, sign by sign"), r'<h2 id="compiler"')):
            m = re.search(before, text)
            if block and m:
                text = text[:m.start()] + block + "\n" + text[m.start():]
                placed += 1
        done += placed > 0
        tp.write_text(text, encoding="utf-8", newline="\n")
    print(f"catalogue: {n} chains; key tables on {done} write-ups, {skipped} without signs in the catalogue")


if __name__ == "__main__":
    main()
