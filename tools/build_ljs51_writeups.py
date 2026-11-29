"""Publish the individual casebook transcriptions from the reviewed corpus tables."""
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CORPUS = ROOT / "targets" / "ljs51corpus"
RAW = "https://github.com/dbourdeau/cyphersolver/blob/main/targets/ljs51corpus/"
SITE = "https://dbourdeau.github.io/cyphersolver/"
sys.path.insert(0, str(DOCS))
import _methods as methods

EXISTING = {"48r.8": "ljs51f48r", "106v.6": "qaysarani1350",
            "63v.trees": "ljs51-tree-script"}
PARTIAL_KEY = {"88v.10"}
UNALIGNED_PLAINTEXT = {"3v.12", "98v.10"}
CATALOGUE = {"1r.2": 3938, "12v.8": 3939, "12v.11": 3940,
             "3v.12": 3941, "98v.10": 3942, "30v.7": 3943}
DATE = "29 Nov 2026"
MANUSCRIPT_DATE = "text c. 1330–1361; copy 15th c."


def sections(prefix):
    result = {}
    for path in sorted((CORPUS / "texts").glob(f"{prefix}_*.md")):
        parts = re.split(r"^## ([^\n]+)\n", path.read_text(encoding="utf-8"), flags=re.M)
        for identifier, material in zip(parts[1::2], parts[2::2], strict=True):
            if identifier in result:
                raise ValueError(f"Duplicate {prefix} entry: {identifier}")
            result[identifier] = (material.strip(), path.name)
    return result


def classification(identifier, open_states):
    state = open_states.get(identifier)
    if state is None:
        return methods.DECIPH, "complete", "The manuscript preserves the full reading. The Arabic below is the corpus transcription, with doubtful text marked in the source."
    if identifier in PARTIAL_KEY:
        return methods.ADJ_PT, "partial", "A partial manuscript reading supports a consistent key for the surviving signs. One damaged letter group remains open."
    if identifier in UNALIGNED_PLAINTEXT:
        return methods.NOT, "none", "The manuscript supplies candidate plaintext, but the recorded tests did not establish a consistent alignment with this cipher."
    if state == "not read":
        return methods.NOT, "none", "The corpus inventory records the ciphertext, but no reading was established."
    raise ValueError(f"Unreviewed outcome for {identifier}: {state}")


def details(cipher):
    facts = []
    transcription = []
    for line in cipher.splitlines():
        if line.startswith("- "):
            name, _, value = line[2:].partition(":")
            if name.startswith(("Sign labels by line", "Trees (")):
                continue
            facts.append(f"<dt>{escape(name)}</dt><dd>{escape(value.strip())}</dd>")
        elif line.startswith("    "):
            transcription.append(line.strip())
    blocks = "<dl>" + "".join(facts) + "</dl>"
    if transcription:
        blocks += "<h3>Signs in reading order</h3><pre>" + escape("\n".join(transcription)) + "</pre>"
    return blocks


def render(entry, identifier, cipher, arabic, cfile, afile, images):
    label = escape(entry["label"])
    selector = identifier.replace("+", "")
    scan_links = " · ".join(
        f'<a href="ljs51-book/detail/0084_{image:04d}.jpg">Manuscript image {image:04d}</a>'
        for image in images
    )
    paragraphs = arabic.split("\n\n", 1)
    reading = f'<p>{escape(arabic)}</p>'
    if not arabic.startswith("[no plaintext:"):
        heading = "Full transcription" if entry["extent"] == "complete" else "Recorded plaintext evidence"
        reading = f'<h3>{heading}</h3><blockquote lang="ar" dir="rtl">{escape(paragraphs[0])}</blockquote>'
        if len(paragraphs) == 2:
            reading += f"<p>{escape(paragraphs[1])}</p>"
    related = ""
    if identifier == "63v.1":
        related = '<p>The same couplet also appears in <a href="ljs51-tree-script.html">tree script</a> on this folio.</p>'
    if identifier in CATALOGUE:
        related += f'<p><a href="solve/{CATALOGUE[identifier]}.html">Open catalogue entry {CATALOGUE[identifier]}</a></p>'
    key_link = ""
    if (CORPUS / "keys_eye" / f"{identifier}.json").is_file():
        key_id = escape(identifier)
        key_link = f'<li><a href="{RAW}keys_eye/{key_id}.json">Sign-by-sign key record or inventory</a></li>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label}</title>
<link rel="stylesheet" href="style.css">
</head>
<body id="top" class="nojs">
<!-- site:nav -->
<section class="hero">
<p class="kicker">Penn LJS 51 · Cipher {escape(identifier)}</p>
<h1>{label}</h1>
<p class="sub">{escape(entry['blurb'])}</p>
</section>
<main>
<p><a href="ljs51corpus.html#individual-ciphers">Penn LJS 51 casebook and cipher index</a></p>
<h2>Manuscript and ciphertext</h2>
<p>University of Pennsylvania, Kislak Center, LJS 51. {scan_links}</p>
{details(cipher)}
<h2>Reading</h2>
{reading}
{related}
<h2>Source records</h2>
<p>The corpus transcriptions were made with AI assistance. The source records give the evidence and uncertainties for this cipher.</p>
<ul>
<li><a href="{RAW}texts/{cfile}#{selector}">Cipher transcription</a></li>
<li><a href="{RAW}texts/{afile}#{selector}">Arabic transcription and textual evidence</a></li>
{key_link}
</ul>
</main>
<!-- site:footer -->
<script src="site.js" defer></script>
</body>
</html>
"""


def replace_block(text, start, end, content):
    return re.sub(re.escape(start) + r".*?" + re.escape(end),
                  lambda _: start + "\n" + content + "\n" + end, text, count=1, flags=re.S)


def update_readme(rows):
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^\| \*\*The cipher casebook in Penn LJS 51\*\*.*\n", "", text, flags=re.M)
    text = text.replace("the same Arabic couplet in two encipherments, along with its plaintext",
                        "the same Arabic couplet in tree script and in a separate letter-sign cipher, along with its plaintext")
    text = text.replace("Both encipherments are counted here, outside the casebook tally.",
                        "This row counts the tree-script encipherment. The letter-sign version has its own result.")
    text = re.sub(r"^\| \*\*Penn LJS 51, cipher .*?ljs51-cipher-[\w-]+\.html\) \|\n", "", text, flags=re.M)
    for method, items in rows.items():
        index = text.index(methods.SECTION[method])
        first_row = re.search(r"^\|[-: |]+\|\n", text[index:], re.M)
        if not first_row:
            raise ValueError(f"No results table for {method}")
        pos = index + first_row.end()
        text = text[:pos] + "".join(items) + text[pos:]
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    ciphers, readings = sections("cipher"), sections("arabic")
    stats = json.loads((CORPUS / "texts" / "stats.json").read_text(encoding="utf-8"))
    open_states = {identifier: state for identifier, state, _ in stats["open"]}
    assert set(ciphers) == set(readings) and len(ciphers) == stats["documents"]
    data, links = [], []
    rows = {method: [] for method in (methods.DECIPH, methods.ADJ_PT, methods.NOT)}
    for identifier, (cipher, cfile) in ciphers.items():
        if identifier in EXISTING:
            continue
        arabic, afile = readings[identifier]
        method, extent, description = classification(identifier, open_states)
        slug = "ljs51-cipher-" + re.sub(r"[^a-z0-9]+", "-", identifier)
        label = f"Penn LJS 51, cipher {identifier}"
        location = cipher.splitlines()[0].removeprefix("- Where: ")
        images = sorted({int(image) for image in re.findall(r"image (\d+)", location)})
        assert images and all((DOCS / f"ljs51-book/detail/0084_{image:04d}.jpg").is_file() for image in images), identifier
        entry = dict(slug=slug, label=label, title=label, year="c. 1330–61", y=1345,
                     place="Syria or Egypt", st=methods.status_class(method, extent),
                     stt=methods.badge(method, extent), method=method, extent=extent,
                     blurb=description, rights="Manuscript images: University of Pennsylvania Libraries, LJS 51, via OPenn")
        data.append(entry)
        (DOCS / f"{slug}.html").write_text(render(entry, identifier, cipher, arabic, cfile, afile, images),
                                           encoding="utf-8", newline="\n")
        note = f"{description} Location: {location.replace('|', ' / ')}."
        rows[method].append(f"| **{label}** | {MANUSCRIPT_DATE} | {DATE} | {extent} | {note} | [write-up]({SITE}{slug}.html) |\n")
        links.append((identifier, slug, entry["stt"]))
    existing_labels = {"48r.8": "ciphertext-only break", "106v.6": "key from adjacent plaintext · partial",
                       "63v.trees": "existing decipherment"}
    links.extend((identifier, slug, existing_labels[identifier]) for identifier, slug in EXISTING.items())
    links.sort(key=lambda item: [(0, int(part)) if part.isdecimal() else (1, part)
                                 for part in re.split(r"(\d+)", item[0])])
    (DOCS / "_ljs51_writeups.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                               encoding="utf-8", newline="\n")
    update_readme(rows)
    overview = DOCS / "ljs51corpus.html"
    text = overview.read_text(encoding="utf-8")
    start, end = "<!-- ljs51-index:start -->", "<!-- ljs51-index:end -->"
    index = '<section id="individual-ciphers"><h2>Individual cipher write-ups</h2>\n'
    index += '<p>This casebook is an overview. The results ledger counts the individual ciphers, including the two separate encipherments on folio 63v. The corpus totals below describe the underlying transcription.</p>\n'
    index += f'<details><summary>Browse all {len(links)} ciphers by folio</summary>\n<ul>\n'
    index += "\n".join(f'<li><a href="{slug}.html">Cipher {escape(identifier)}</a> · {outcome}'
                       '</li>'
                       for identifier, slug, outcome in links)
    index += "\n</ul></details></section>"
    if start not in text:
        text = text.replace("<main>", f"<main>\n{start}\n{end}", 1)
    overview.write_text(replace_block(text, start, end, index), encoding="utf-8", newline="\n")
    print(f"{len(links)} individual write-ups, {len(data)} generated")
    print(dict(Counter(entry["stt"] for entry in data)))


if __name__ == "__main__":
    main()
