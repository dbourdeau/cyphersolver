"""Publish the individual casebook transcriptions from the reviewed corpus tables."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import argparse
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CASEBOOK_TITLE = "Ibn al-Durayhim’s Cipher Casebook (Penn LJS 51)"
CORPUS = ROOT / "targets" / "ljs51corpus"
RAW = "https://github.com/dbourdeau/cyphersolver/blob/main/targets/ljs51corpus/"
SITE = "https://cyphersolver.com/"
sys.path.insert(0, str(DOCS))
import _methods as methods

EXISTING = {"48r.8": "ljs51f48r", "106v.6": "qaysarani1350",
            "63v.trees": "ljs51-tree-script"}
PARTIAL_KEY = set()   # 88v.10 moved to EXTERNAL on 13 Dec 2026 (issue #2070)
UNALIGNED_PLAINTEXT = set()   # 98v.10 moved to CIPHERTEXT on 27 Dec 2026
# A proposed reading that is not adopted: the outcome stays "not solved", and the HTML fragment in
# targets/ljs51corpus/writeups/<id>.html (reading_<id>.md has the full account) goes in the Reading section.
PROPOSED = set()
# Read in part from a later reader's red letters over the signs, with no written copy (reading_<id>.md and an
# HTML fragment in targets/ljs51corpus/writeups/<id>.html, placed in the Reading section): id -> (signs read, signs)
PARTIAL_READ = {"1r.2": (40, 76)}
LANDED = {"1r.2": "1 Dec 2026", "30v.7": "2 Dec 2026", "3v.12+49r.1": "2 Dec 2026", "88v.10": "13 Dec 2026", "98v.10": "27 Dec 2026"}   # a reading that landed after the pages of 29 Nov
CATALOGUE = {"1r.2": 3938}
# No written solution fits and no outside copy is known: the key came from the signs alone (reading_<id>.md, solve_98v/). Catalogue
# 3942 was taken out with the page. The HTML fragment in targets/ljs51corpus/writeups/<id>.html goes in the Reading section.
CIPHERTEXT = {
    "98v.10": "Fifteen of the 17 signs were recovered from the ciphertext alone. The other two are inferred, one from a similar poem by "
              "Ibn Nubāta and one from the sense. The text is a four-line joke about an old fur. The verse on the next page does not fit.",
}
CIPHERTEXT_READING = {
    "98v.10": ('<p>That is the key applied to the 51 signs, with <span lang="ar">ة</span> written <span lang="ar">ه</span>. With vowels, '
               'as four short lines of the metre rajaz, rhyming a a b a:</p>'
               '<blockquote lang="ar" dir="rtl" translate="no">لي فروةٌ لم أرضَها<br>طولاً جعلتُ عرضَها<br>عتيقةٌ دبّرتُها<br>فاعجبْ ورثتُ أرضَها</blockquote>'),
}
# Key rebuilt by the project from a passage in clear beside the cipher, before the compiler's solution was found on a
# displaced leaf (targets/ljs51corpus/solve_30v/REPORT.md, 2 Dec 2026). Catalogue 3943 was taken out with the page.
ADJACENT = {
    "30v.7": "A line in plain Arabic on the same page gives the cipher’s first seven words. That line gave the project the key. "
             "The end of the cipher and the compiler’s own answer were then found on another leaf, f. 4r, which is bound in the "
             "wrong place. His answer matches the reading word for word.",
}
ADJACENT_CONTEXT = ("The translation follows the reading above. The compiler’s written solution, on f. 4r l.4–7, has the "
                    "same words (with يرى, حوى and جملة in his spelling).")
# One cipher written across two leaves that are no longer together, with the compiler's plaintext in the volume
# (keys_eye/<id>.json; 3v.12 + 49r.1: solve_30v/REPORT.md, 2 Dec 2026, when catalogue 3941 was taken out).
JOINED = {
    "3v.12+49r.1": "The compiler wrote the answer, two verses, in plain Arabic on f. 49r. The cipher starts on f. 3v and ends on "
                   "f. 49r, two leaves that are now far apart. The project found that they belong together.",
}
# No plaintext in the volume; the clear text was found outside it (targets/ljs51corpus/solve_12v/REPORT.md, 1 Dec 2026).
# Catalogue 3939 and 3940 were taken out when they were read.
EXTERNAL = {
    "12v.8": "The manuscript gives no plaintext: the solver “solved it and wrote nothing on it”. The project found the clear text "
             "outside the volume: the first verse of a two-verse epigram attributed to ʿAbd al-Ṣamad ibn al-Muʿadhdhal (d. c. 240/854–5), "
             "whose second verse is cipher 12v.11. A pattern search of a corpus of classical Arabic verse found that second verse; "
             "the line before it has the word lengths of this cipher’s nine groups. One key fits 40 of the 41 signs.",
    "12v.11": "The manuscript gives no plaintext. The project found the clear text outside the volume, the second verse of the "
              "epigram attributed to ʿAbd al-Ṣamad ibn al-Muʿadhdhal whose first verse is cipher 12v.8, by a pattern search of a verse "
              "corpus. One key fits all 34 signs (one sign serves for both ت and ث); the cipher stops before the closing repeat of the name Yaḥyā ibn Aktham.",
}
EXTERNAL["88v.10"] = ("All 44 signs have a value. The compiler’s copy of the answer is torn at the end; a verse in al-Durr al-farīd has "
                      "the cipher’s pattern of repeated signs and fills it. The dots on three signs are read by eye from the scan.")
# A cipher whose manuscript copy of the answer exists but is torn, so the verse was matched in an outside text: the
# paragraph under the Arabic, the English block and extra source links (88v.10, issue #2070)
EXTERNAL_READING = {
    "88v.10": "<p>The verse as enciphered, letter for letter from the key below (44 signs, 44 letters; ة is written ه). The compiler&rsquo;s own written copy, on f. 89r l.1&ndash;2, is torn through its second line, so the end of the verse is supplied from the anthology below and is not read from the page.</p>",
}
EXTERNAL_ENGLISH = {
    "98v.10": ("<h3>English translation</h3><blockquote><p>I have a fur that did not please me;<br>I turned its width to length.<br>"
               "An old one, I made it do:<br>now marvel, I have inherited its land!</p></blockquote>"
               "<p>The compiler calls the verse his own: &ldquo;of my difficult verse&rdquo; (<span lang=\"ar\">من نظمي الصعب</span>, f. 98v, line 9). "
               "The manuscript as bound has no written solution. No Arabist has checked the text or the translation.</p>\n"),
    "88v.10": ("<h3>English translation</h3><p>Infatuated with contradicting me: if I said to her &ldquo;the day of al-Ghadīr&rdquo;, she would say &ldquo;the night of the Cave&rdquo;. The wording follows the verse as the contributor gave it; the translation has not been checked by an Arabist.</p>\n"
               "<p>The compiler introduces the cipher on f. 88v l.7&ndash;9: he dictated this verse from memory to Shaykh Shihāb al-Dīn al-Mutarjim, who enciphered it for the master; on l.13: he solved it and sent it. His own copy of the answer, on f. 89r l.1&ndash;2, has the first line and part of the second, with the hole; as transcribed it has <span lang=\"ar\" dir=\"rtl\" translate=\"no\">العذير</span> where the cipher gives <span lang=\"ar\" dir=\"rtl\" translate=\"no\">الغدير</span>, the same letters apart from the dots, which the transcription already marked as unclear. The catchword at the foot of 88v is <span lang=\"ar\" dir=\"rtl\" translate=\"no\">مشعوف</span>.</p>\n"),
}
EXTRA_SOURCES = {
    "98v.10": ['<li><a href="https://github.com/dbourdeau/cyphersolver/tree/main/targets/ljs51corpus/solve_98v">Search scripts, controls and their output</a></li>',
               '<li><a href="https://raw.githubusercontent.com/OpenITI/0775AH/master/data/0768IbnNubataShacir/0768IbnNubataShacir.Diwan/0768IbnNubataShacir.Diwan.JK007636-ara1">OpenITI text of Ibn Nubāta, Dīwān (JK007636), page marker V01P1143: the epigram on the jubba</a></li>'],
    "88v.10": ['<li><a href="https://github.com/dbourdeau/cyphersolver/issues/2070">Issue #2070: the verse, the three corrections and the pattern-check script (Cameron Wendt)</a></li>',
               '<li><a href="https://github.com/OpenITI/0725AH/blob/1c14df8ff4ca37622d678a3a7e76f915848f3f88/data/0710IbnAydamurMustacsimi/0710IbnAydamurMustacsimi.DurrFarid/0710IbnAydamurMustacsimi.DurrFarid.Sham19Y0020762-ara1">OpenITI text of al-Durr al-farīd, revision used for the match</a></li>'],
}
# Extra rows of the At a glance box, per cipher: (row label, text)
GLANCE = {
    "88v.10": [("What it says", "A love verse: she so loves to contradict him that if he said “the day of al-Ghadīr” she would say “the night of the Cave”."),
               ("Still open", "No person has checked the dots on signs 3, 27 and 42 on the master image. Whose verse it is, and whether the compiler wrote it or quoted it, is not known."),
               ("Credit", "Cameron Wendt (GitHub cameronswendt) found the verse and proposed the three corrections, working with ChatGPT.")],
    "30v.7": [("What it says", "A short, bawdy piece of rhymed prose about an old shaykh from Najd."),
              ("Still open", "One sign may be a second sign for د or just a loose form of it. No Arabist has checked the reading."),
              ("Credit", "Brice Dudout saw that the cipher ran on to a lost or displaced leaf, and reviewed the page.")],
    "3v.12+49r.1": [("What it says", "Two verses about doves cooing in a tree."),
                    ("Still open", "Six signs rest on the verse alone. How f. 3 came just before f. 49 is not explained. No Arabist has checked the text."),
                    ("Credit", "Brice Dudout rebuilt the key from a separate transcription and corrected one word.")],
    "12v.8": [("What it says", "The first verse of an epigram: she asks the poet to humble himself for her glory."),
              ("Still open", "One sign stands for two letters. The verse has not been checked against a printed edition."),
              ("Credit", "Brice Dudout reviewed the page and checked the disputed signs blind.")],
    "12v.11": [("What it says", "The second verse: she tells the poet to ask Yaḥyā ibn Aktham for a favour. He answers: ask his Lord."),
               ("Still open", "The last words of the translation need an Arabist. The verse has not been checked against a printed edition."),
               ("Credit", "Brice Dudout reviewed the page. His own solver had found five of the nine words before this result.")],
    "98v.10": [("What it says", "The poet has a fur he does not like. He turns its width to length, makes it do, and jokes that he has inherited its land."),
               ("Still open", "The signs for د in “made it do” and ث in “inherited” occur once each and are inferred. No Arabist has checked the Arabic."),
               ("Credit", "Brice Dudout, with a separate Claude session, checked the signs, the metre and the rhyme of the first proposal, ruled out one reading of the last verb and left two signs open.")],
    "1r.2": [("What it says", "Verse 1: at the gate of the Commander of the Faithful there is a lion."),
             ("Still open", "All of verse 2, and one word of verse 1 (“fury”)."),
             ("Credit", "Brice Dudout reviewed the page. His corrections are in the text.")],
}
# people credited on one cipher's page (contributors.json ids, _credits.py roles)
CREDITED = {
    "30v.7": [{"who": "dudout", "role": "verification"}],
    "3v.12+49r.1": [{"who": "dudout", "role": "verification"}],
    "12v.8": [{"who": "dudout", "role": "verification"}],
    "12v.11": [{"who": "dudout", "role": "verification"}],
    "1r.2": [{"who": "dudout", "role": "verification"}],
    "98v.10": [{"who": "dudout", "role": "verification"}],
    "88v.10": [{"who": "cameronswendt", "role": "solution"}],
}
CONTEMPORARY = {"who": "contemporary", "role": "key or decipherment used"}
DATE = "29 Nov 2026"
MANUSCRIPT_DATE = "text c. 1330–1361; copy 15th c."
WRITINGS = DOCS / "ljs51-cipher-images"
OPPENN = "https://openn.library.upenn.edu/Data/0001/ljs51/"


def sections(prefix):
    result = {}
    for path in sorted((CORPUS / "texts").glob(f"{prefix}_*.md")):
        parts = re.split(r"^## ([^\n]+)\n", path.read_text(encoding="utf-8"), flags=re.M)
        for identifier, material in zip(parts[1::2], parts[2::2], strict=True):
            if identifier in result:
                raise ValueError(f"Duplicate {prefix} entry: {identifier}")
            result[identifier] = (material.strip(), path.name)
    return result


def translation_records():
    records = {}
    for path in sorted(CORPUS.glob("translation_0*.md")):
        parts = re.split(r"^## ([^\n]+)\n", path.read_text(encoding="utf-8"), flags=re.M)
        for title, block in zip(parts[1::2], parts[2::2], strict=True):
            blocks = re.findall(r"^\*\*(?:English|Translation)[^*]*\*\*[^\S\n]*(.*?)(?=^\*\*|^---|\Z)",
                                block, flags=re.M | re.S)
            english = "\n\n".join(part.strip() for part in blocks if part.strip())
            notes = re.findall(r"^\*\*(?:Metre|Note|Technique note)[^*]*\*\*[^\S\n]*(.*?)(?=^\*\*|^---|\Z)",
                               block, flags=re.M | re.S)
            if english:
                records[title.split()[0]] = (english, " ".join(note.strip() for note in notes if note.strip()), path.name)
    supplement = CORPUS / "translation_supplement.md"
    parts = re.split(r"^## ([^\n]+)\n", supplement.read_text(encoding="utf-8"), flags=re.M)
    for title, block in zip(parts[1::2], parts[2::2], strict=True):
        paragraphs = re.split(r"\n\s*\n", block.strip())
        identifier = title.split()[0]
        if identifier == "20r.8+47r.1":
            english = next(p for p in paragraphs if p.startswith("1. What"))
            english += "\n\nVerses 6–8\n\n" + records["47r.1"][0]
        elif identifier == "46v.11+13r.1":
            english = next(p for p in paragraphs if p.startswith("I said to my soul"))
        elif identifier == "3v.12+49r.1":
            english = next(p for p in paragraphs if p.startswith("At forenoon"))
        elif identifier == "63v.1":
            english = next(p for p in paragraphs if p.startswith("My member"))
        elif identifier == "1r.2":
            english = next(p for p in paragraphs if p.startswith("At the gate"))
        else:
            raise ValueError(f"Unreviewed translation supplement: {title}")
        notes = "\n\n".join(p for p in paragraphs if p.startswith(("The compiler", "The referent", "(confidence")))
        records[identifier] = (english, notes, supplement.name)
    return records


def write_book_translations(ciphers, translations, open_states, images):
    """Index published translations by scan and manuscript line range."""
    import cv2

    viewer = DOCS / "library"
    pages = {page["id"]: page["label"] for page in json.loads((viewer / "pages.json").read_text(encoding="utf-8"))}
    overlays = {}

    def add(location, english, slug, status=None):
        by_page = {}
        for folio, first, last, number in re.findall(r"f\. (\d+[rv]) l\.(\d+)-(\d+) \(image (\d+)\)", location):
            image = f"0084_{int(number):04d}"
            if pages.get(image) != f"fol. {folio}":
                raise ValueError(f"Book scan {image} does not match folio {folio}")
            by_page.setdefault(image, []).append((folio, int(first), int(last)))
        if not by_page:
            raise ValueError(f"No book locations for {slug}: {location}")
        text = re.sub(r"(?m)^> ?", "", english.strip())
        text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", text)
        coverage = " · ".join(
            f"f. {folio}, {'line ' + str(first) if first == last else f'lines {first}–{last}'}"
            for spans in by_page.values() for folio, first, last in spans
        )
        for image, spans in by_page.items():
            entry = dict(lines=coverage, text=text, href=f"../{slug}",
                         spans=[(first, last) for _, first, last in spans])
            if status:
                entry["status"] = status
            overlays.setdefault(image, []).append(entry)

    for identifier, (cipher, _) in ciphers.items():
        if identifier not in translations or identifier in EXISTING:
            continue
        location = cipher.splitlines()[0].removeprefix("- Where: ")
        english, _, _ = translations[identifier]
        method, extent, _ = classification(identifier, open_states)
        status = "Candidate reading" if method == methods.NOT else "Partial reading" if extent == "partial" else None
        slug = "ljs51-cipher-" + re.sub(r"[^a-z0-9]+", "-", identifier) + ".html"
        if identifier == "63v.1":
            slug = "ljs51-tree-script.html#translation"
        add(location, english, slug, status)

    riddle = (ROOT / "targets/ljs51f48r/translation_en.md").read_text(encoding="utf-8")
    riddle_quote = "\n".join(line for line in riddle.splitlines() if line.startswith("> "))
    add("f. 48r l.8-13 (image 0100); f. 48v l.1-13 (image 0101); f. 21r l.1-5 (image 0046)",
        riddle_quote, "ljs51f48r.html", "Reading with uncertainties")
    verses = (ROOT / "targets/qaysarani1350/translation_en.md").read_text(encoding="utf-8").split("\n\n")[1]
    add("f. 106v l.6-12 (image 0217)", verses, "qaysarani1350.html", "Partial reading")
    cv2.setNumThreads(1)
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(lambda item: register_translation_regions(viewer, images, *item), overlays.items()))
    (viewer / "translations.json").write_text(json.dumps(overlays, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                                               encoding="utf-8", newline="\n")


def register_translation_regions(viewer, images, name, entries):
    import cv2
    import numpy as np
    from build_ljs51_detail import register_page

    number = int(name.rsplit("_", 1)[1])
    lines = source_lines(images, number)
    master = cv2.imread(str(images / "master" / f"{name}.tif"))
    page = cv2.imread(str(viewer / "pages" / f"{name}.jpg"))
    gray = cv2.cvtColor(page, cv2.COLOR_BGR2GRAY)
    transform = register_page(master, gray, name, cv2.SIFT_create(nfeatures=1400), cv2.BFMatcher())
    height, width = gray.shape
    entries.sort(key=lambda entry: entry["spans"][0][0])
    for entry in entries:
        regions = []
        for first, last in entry.pop("spans"):
            selected = [line for line in lines if first <= line["index"] <= last]
            if not selected:
                print(f"No manuscript coordinates for {name}, lines {first}-{last}")
                continue
            boxes = [(line["x0"], line["y0"], line["x1"], line["y1"]) for line in selected]
            boxes += [red["box"] for line in selected for red in line.get("red_letters", [])]
            corners = np.float32([(x, y) for left, top, right, bottom in boxes
                                  for x in (left, right) for y in (top, bottom)])
            points = corners @ transform[:, :2].T + transform[:, 2]
            x0, y0 = np.maximum(points.min(axis=0) - [5, 3], [0, 0]).astype(int)
            x1, y1 = np.minimum(points.max(axis=0) + [5, 3], [width, height]).astype(int)
            sample = page[y0:y1, x0:x1]
            if sample.size == 0:
                raise ValueError(f"Empty texture region for {name}, lines {first}–{last}")
            light = gray[y0:y1, x0:x1]
            paper = np.median(sample[light >= np.percentile(light, 65)], axis=0)
            regions.append(dict(box=[round(x0/width, 5), round(y0/height, 5),
                                     round(x1/width, 5), round(y1/height, 5)],
                                paper=[int(value) for value in paper[::-1]]))
        entry["regions"] = regions


@lru_cache(maxsize=32)
def source_lines(images, number):
    path = images / "signs_v2" / f"{number:04d}" / "lines.json"
    return json.loads(path.read_text(encoding="utf-8"))["lines"]


def manuscript_crops(slug, location, images):
    figures = []
    for folio, first, last, number in re.findall(
            r"f\. (\d+[rv]) l\.(\d+)-(\d+) \(image (\d+)\)", location):
        number, first, last = int(number), int(first), int(last)
        selected = [line for line in source_lines(images, number) if first <= line["index"] <= last]
        if not selected:
            continue
        boxes = [(line["x0"], line["y0"], line["x1"], line["y1"]) for line in selected]
        boxes += [tuple(red["box"]) for line in selected for red in line.get("red_letters", [])]
        bounds = tuple((min if k < 2 else max)(box[k] for box in boxes) + (-46 if k < 2 else 46)
                       for k in range(4))
        name = f"{slug}_{number:04d}-{first}-{last}.jpg"
        path = WRITINGS / name
        if not path.is_file() or path.stat().st_size >= 400_000:
            with Image.open(images / "master" / f"0084_{number:04d}.tif") as source:
                x0, y0, x1, y1 = bounds
                crop = source.crop((max(0,x0), max(0,y0), min(source.width,x1), min(source.height,y1))).convert("RGB")
                crop.thumbnail((1100, 1600), Image.Resampling.LANCZOS)
                for quality in range(86, 59, -4):
                    crop.save(path, quality=quality, optimize=True)
                    if path.stat().st_size < 400_000:
                        break
                else:
                    raise ValueError(f"Crop exceeds 400 KB: {path}")
        with Image.open(path) as crop:
            width, height = crop.size
        excerpt = f"Folio {folio}, lines {selected[0]['index']}–{selected[-1]['index']}"
        figures.append(f'<figure data-credit="University of Pennsylvania, Kislak Center, LJS 51, f. {folio}, via OPenn (image {number:04d})"><a href="library/detail/0084_{number:04d}.jpg"><img src="ljs51-cipher-images/{name}" width="{width}" height="{height}" '
                       f'alt="Manuscript excerpt from Penn LJS 51, {excerpt.lower()}" loading="lazy"></a>'
                       f'<figcaption>{excerpt}.</figcaption></figure>')   # the site build adds the credit from data-credit
    if not figures:
        raise ValueError(f"No manuscript excerpts for {slug}: {location}")
    return "\n".join(figures)


def translation_html(record, confirmed, external=False, context=None, notes_shown=True):
    if record is None:
        return ""
    english, notes, filename = record
    notes = notes if notes_shown else ""
    paragraphs = [re.sub(r"(?m)^>\s?", "", p).strip() for p in english.split("\n\n")]
    text = "".join(f"<p>{escape(p)}</p>" for p in paragraphs if p)
    given = context
    heading = "English translation" if confirmed else "English translation of the candidate plaintext"
    context = ("This translation follows the verse as found in the poetry corpus (aldiwan.net via the Ashaar dataset); "
               "the manuscript has no clear copy. The Arabic above follows the sign alignment." if external else
               "This translation follows the manuscript’s clear copy as recorded in the corpus translation files. "
               "Where it differs, the Arabic above follows the sign alignment.")
    if not confirmed:
        context = "The clear passage is translated here as proposed evidence. Its alignment with the ciphertext remains unconfirmed."
    if given is not None:
        context = given
    return (f'<h3>{heading}</h3><p>{context}</p><blockquote>{text}</blockquote>'
            + (f'<p>{escape(notes)}</p>' if notes else "")
            + f'<p><a href="{RAW}{filename}">Translation notes and confidence</a></p>')


def classification(identifier, open_states):
    state = open_states.get(identifier)
    if identifier in EXTERNAL:
        return methods.EXT_PT, "complete", EXTERNAL[identifier]
    if identifier in ADJACENT:
        return methods.ADJ_PT, "complete", ADJACENT[identifier]
    if identifier in CIPHERTEXT:
        return methods.CT, "complete", CIPHERTEXT[identifier]
    if state is None and identifier in JOINED:
        return methods.DECIPH, "complete", JOINED[identifier]
    if state is None:
        return methods.DECIPH, "complete", "The manuscript preserves the full reading. The Arabic below is the corpus transcription, with doubtful text marked in the source."
    if identifier in PARTIAL_READ:
        return methods.ADJ_PT, "partial", ("A later reader’s red letters over the signs, with the sign shapes, give the first of the "
                                           "two verses: 40 of the 76 signs. The second verse is not deciphered: a wording proposed from its red letters after image enhancement was not confirmed by an independent check.")
    if identifier in PARTIAL_KEY:
        return methods.ADJ_PT, "partial", "A partial manuscript reading supports a consistent key for the surviving signs. One damaged letter group remains open."
    if identifier in UNALIGNED_PLAINTEXT:
        return methods.NOT, "none", "The manuscript supplies candidate plaintext, but the recorded tests did not establish a consistent alignment with this cipher. A different four-line verse is proposed, found by a model and checked by another model session, and is not adopted."
    if state == "not read":
        return methods.NOT, "none", "The corpus inventory records the ciphertext, but no reading was established."
    raise ValueError(f"Unreviewed outcome for {identifier}: {state}")


def fact_list(facts):
    """The section 01 facts as labelled rows (style.css dl.facts). "Where" is left out: the glance box above already
    gives the location."""
    return ('<dl class="facts">' + "".join(f"<dt>{escape(n)}</dt><dd>{escape(v)}</dd>" for n, v in facts
                                          if n != "Where") + "</dl>")


def details(identifier, cipher):
    facts = []
    transcription = []
    for line in cipher.splitlines():
        if line.startswith("- "):
            name, _, value = line[2:].partition(":")
            if name.startswith(("Sign labels by line", "Trees (")):
                continue
            # "Sign inventory (2r.4)" on the page of 2r.4: the record id repeats the page's own; a merged page keeps it
            name = name.removesuffix(f" ({identifier})")
            facts.append((name, value.strip()))
        elif line.startswith("    "):
            transcription.append(line.strip())
    blocks = fact_list(facts)
    if transcription:
        blocks += "<h3>Signs in reading order</h3><pre>" + escape("\n".join(transcription)) + "</pre>"
    return blocks


def partial_details(identifier, cipher):
    """Section 01 for a cipher read in part from its red letters: the count on the reviewed boxes, and the letters
    line by line on that numbering (keys_eye/<id>.json, "reading"), instead of the earlier by-eye S-label inventory."""
    keys = json.loads((CORPUS / "keys_eye" / f"{identifier}.json").read_text(encoding="utf-8"))
    reading = keys["reading"]
    # labels only: the dividers are shown with the letters, from the reading table
    labels = {int(line.rsplit(".", 1)[1]): " ".join(value.replace("|", " ").split())
              for line, value in keys["cipher_lines"].items()}
    record = {}
    for line in cipher.splitlines():
        if line.startswith("- "):
            name, _, value = line[2:].partition(":")
            record[re.sub(r" \(.*", "", name)] = value.strip()
    read, total = PARTIAL_READ[identifier]
    by_line = re.search(r"76 signs by line ([0-9, ]+)", reading["numbering"])[1].strip()
    v1, v2 = reading["verse_1"], reading["verse_2"]
    facts = [
        ("Where", record["Where"]),
        ("Signs", f"{total} on the reviewed boxes, by line {by_line}: verse 1 is signs {v1['signs'].replace('-', '–')} "
                  f"({len(v1['letters'])}), verse 2 is signs {v2['signs'].replace('-', '–')} ({len(v2['letters'])}). The word "
                  "dividers, a stem under three dots, are not counted. An earlier by-eye inventory counted 79, because it split two "
                  "signs in two; it is kept in the key record as inventory_2026_11."),
        ("Sign inventory", record["Sign inventory"]),
        ("Red letters", record["Red gloss"].removeprefix("yes - ")),
    ]
    # the record's notes read as sentences on the page: a capital, en dashes in line ranges, a typographic apostrophe
    tidy = lambda v: re.sub(r"(\d)-(\d)", "\\1–\\2", v[:1].upper() + v[1:]).replace("'", "’").rstrip(".") + "."
    facts = [(n, tidy(v)) for n, v in facts]
    blocks = fact_list(facts)
    lines = {}
    no_stroke = set(reading.get("word_breaks_without_divider", []))
    for verse in (v1, v2):
        for sign, letter, divider in verse["letters"]:
            row = lines.setdefault(int(sign.split(".")[0]), [])
            if divider:
                row.append("‖" if sign == v2["letters"][0][0] else "¦" if sign in no_stroke else "|")
            row.append("–" if letter == "?" else f"({letter[0]})" if letter.endswith("?") else letter)
            if sign == reading.get("closing_divider_after"):
                row.append("|")
    rows = "".join(f'<tr><td>{n}</td><td>{sum(1 for x in row if x not in "|‖¦")}</td>'
                   f'<td lang="ar" dir="rtl">{escape(" ".join(row))}</td>'
                   f'<td>{escape(labels.get(n, ""))}</td></tr>' for n, row in lines.items())
    blocks += ("<h3>Letters in reading order</h3>"
               "<p>Each sign on the page, right to left, with the letter read for it: verse 1 in full, verse 2 as far as it "
               "goes. The sign labels give one label to each distinct shape, in order of first occurrence (X1 is an abraded "
               "sign), so a label that recurs is the same sign. In the Letters column:</p>"
               '<ul class="legend">'
               "<li><code>|</code> a word divider; one at the start of a line closes the word on the line before</li>"
               "<li><code>¦</code> a word break with no divider stroke on the page</li>"
               "<li><code>‖</code> the divider that ends verse 1</li>"
               "<li><code>–</code> a sign with no letter yet</li>"
               '<li><code>(ب)</code> a doubtful letter</li></ul>'
               f'<p>The sign-by-sign table is in <a href="{RAW}reading_{identifier}.md">reading_{identifier}.md</a>, the labels in '
               f'<a href="{RAW}keys_eye/{identifier}.json">keys_eye/{identifier}.json</a>.</p>'
               "<table><thead><tr><th>Line</th><th>Signs</th><th>Letters</th><th>Sign labels</th></tr></thead>"
               f"<tbody>{rows}</tbody></table>")
    return blocks


def aligned_details(identifier, cipher):
    """Section 01 for a cipher whose key was rebuilt from an outside text and that has its own write-up fragment: the
    letters line by line from the key record (keys_eye/<id>.json "alignment"), on the sign labels of the reviewed
    master list (sign_relabels.json merges applied), instead of the by-eye inventory alone."""
    keys = json.loads((CORPUS / "keys_eye" / f"{identifier}.json").read_text(encoding="utf-8"))
    # a by-eye label the reviewed list no longer has was merged into another (sign_relabels.json "fixes"); the fixes
    # count boxes on the page (k), which need not match the sign positions of the key record, so labels are mapped whole
    fixes = json.loads((CORPUS / "sign_relabels.json").read_text(encoding="utf-8"))["fixes"]
    reviewed = json.loads((CORPUS / "sign_catalogue.json").read_text(encoding="utf-8"))["chains"].get(identifier, {})
    rename = {r["label"]: r["to"] for r in fixes
              if r.get("chain") == identifier and r.get("to") and r["label"] not in reviewed}
    if identifier in ADJACENT.keys() | JOINED.keys() | CIPHERTEXT.keys():          # labels the reviewed list joined ("merges")
        relabels = json.loads((CORPUS / "sign_relabels.json").read_text(encoding="utf-8"))
        rename.update({r["frm"]: r["to"] for r in relabels["merges"] if r.get("chain") == identifier})
    in_key = {a[2] for a in keys["alignment"]}        # a merge the key record already carries is not news
    merged = sorted((a, b) for a, b in rename.items() if a in in_key)
    letters = {(row, pos): (rename.get(label, label), letter) for row, pos, label, letter, _ in keys["alignment"]}
    record = {}
    for line in cipher.splitlines():
        if line.startswith("- "):
            name, _, value = line[2:].partition(":")
            record[re.sub(r" \(.*", "", name)] = value.strip()
    # counted from the alignment and the sign lines, not the "inventory" block, which can predate a re-read (12v.11)
    align = keys["alignment"]
    groups = [sum(1 for a in align if a[4] == w) for w in sorted({a[4] for a in align})]
    per_line = [sum(1 for t in v.split() if t != "|") for v in keys["cipher_lines"].values()]
    by_eye = len({a[2] for a in align})
    classes = len({label for label, _ in letters.values()})
    facts = [
        ("Where", record["Where"]),
        ("Signs", f"{len(align)} in {len(groups)} word groups of " + ", ".join(map(str, groups))
                  + "; by line " + ", ".join(map(str, per_line)) + ". The dividers are not counted."),
        ("Distinct signs", f"{classes} in the reviewed master list of signs; the by-eye inventory counted {by_eye}"
                           + ("" if not merged else ", before " + ", ".join(f"{a} was merged into {b}" for a, b in merged)) + "."
                           if merged or classes != by_eye else f"{classes}, the same in the by-eye inventory and the reviewed master list of signs."),
        # no "Sign inventory" line: the by-eye summary lists boxes this alphabet lacks; the fragment describes the signs
    ]
    blocks = fact_list(facts)
    rows = ""
    for row, value in keys["cipher_lines"].items():
        pos, out, labs = 0, [], []
        for token in value.split():
            if token == "|":
                out.append("|"); labs.append("|")
                continue
            pos += 1
            label, letter = letters[(row, pos)]
            out.append(letter); labs.append(label)
        n = row.rsplit(".", 1)[-1]
        if identifier in ADJACENT.keys() | JOINED.keys() | CIPHERTEXT.keys():      # line keys like 30v07, on two leaves
            m = re.match(r"^(\d+[rv])(?:_l|\.|)(\d+)$", row)
            n = f"{m[1]} l.{int(m[2])}"
        rows += (f'<tr><td>{n}</td><td>{pos}</td><td lang="ar" dir="rtl">{escape(" ".join(out))}</td>'
                 f'<td>{escape(" ".join(labs))}</td></tr>')
    blocks += ("<h3>Signs and letters in reading order</h3>"
               "<p>Each sign on the page, right to left, with the letter the key gives it. | is a word divider (one at the "
               "start of a line closes the word on the line before). The sign labels give one label to each distinct shape, "
               + ("" if identifier in ADJACENT.keys() | JOINED.keys() | CIPHERTEXT.keys() else "in order of first occurrence, ") + "so a label that recurs is the same sign"
               + "".join(f"; there is no {a}, merged into {b}" for a, b in merged) + ".</p>"
               "<table><thead><tr><th>Line</th><th>Signs</th><th>Letters</th><th>Sign labels</th></tr></thead>"
               f"<tbody>{rows}</tbody></table>")
    return blocks


def correspondent_rows(exchange):
    """Render the documented exchange, leaving uncertain roles unfilled."""
    sender, recipient, *notes = exchange or (None, None)
    rows = [f"<dt>{label}</dt><dd>{escape(name or 'Unclear')}</dd>"
            for label, name in [("From", sender), ("To", recipient)]]
    if notes:
        rows.append(f"<dt>Exchange note</dt><dd>{escape(notes[0])}</dd>")
    return "\n".join(rows)


def render(entry, identifier, cipher, arabic, cfile, afile, images, figures, translation, location, exchange):
    label = escape(entry["label"])
    if identifier == "63v.1":
        destination = "ljs51-tree-script.html#letter-sign-cipher"
        return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{label}</title>
<meta http-equiv="refresh" content="0; url={destination}"></head>
<body><main><p>The letter-sign encipherment is covered in the folio 63v write-up.
<a href="{destination}">Read the letter-sign cipher</a>.</p></main></body></html>
"""
    selector = identifier.replace("+", "")
    # a cipher keyed from an outside text with its own write-up fragment (targets/ljs51corpus/writeups/<id>.html)
    external_fragment = identifier in EXTERNAL and (CORPUS / "writeups" / f"{identifier}.html").is_file()
    scan_links = " · ".join(
        f'<a href="library/detail/0084_{image:04d}.jpg">Manuscript image {image:04d}</a>'
        for image in images
    )
    paragraphs = arabic.split("\n\n", 1)
    reading = f'<p>{escape(arabic)}</p>'
    if not arabic.startswith("[no plaintext:"):
        heading = "Full transcription" if entry["extent"] == "complete" else "Recorded plaintext evidence"
        if identifier in PARTIAL_READ:
            heading = "Verse 1 as read; verse 2 open"
        reading = f'<h3>{heading}</h3><blockquote lang="ar" dir="rtl">{escape(paragraphs[0])}</blockquote>'
        if identifier in PARTIAL_READ:
            reading = (f'<h3>{heading}</h3><blockquote lang="ar" dir="rtl">'
                       f'{escape(paragraphs[0].removesuffix(" [... 9]"))}</blockquote>'
                       "<p>Verse 1 is 40 of the 76 signs, read from the red letters a later reader wrote over the signs, "
                       "from the sign shapes and from the sense; it is in the metre ṭawīl. Verse 2, 36 signs in 10 word "
                       "groups, is not deciphered: a proposed wording is given below with its grounds and the check it did not pass.</p>")
        elif external_fragment and identifier in EXTERNAL_READING:
            reading += EXTERNAL_READING[identifier]
        elif external_fragment:
            reading += ("<p>The verse as enciphered, letter for letter from the key below. The manuscript has no written "
                        "solution; the verse was found outside the volume, as told below.</p>")
        elif identifier in CIPHERTEXT:
            reading += CIPHERTEXT_READING[identifier]
        elif len(paragraphs) == 2:
            reading += f"<p>{escape(paragraphs[1])}</p>"
    related = ""
    if identifier in CATALOGUE:
        related += f'<p><a href="solve/{CATALOGUE[identifier]}.html">Open catalogue entry {CATALOGUE[identifier]}</a></p>'
    key_link = ""
    if (CORPUS / "keys_eye" / f"{identifier}.json").is_file():
        key_id = escape(identifier)
        key_link = f'<li><a href="{RAW}keys_eye/{key_id}.json">Sign-by-sign key record or inventory</a></li>'
    if entry["method"] == methods.NOT and identifier not in UNALIGNED_PLAINTEXT:
        english = "<p>No English translation is available because the cipher remains unread.</p>"
    elif identifier in EXTERNAL_ENGLISH:
        english = EXTERNAL_ENGLISH[identifier] + f'<p><a href="{RAW}{translation[2]}">Translation notes and confidence</a></p>'
    else:
        if translation is None:
            raise ValueError(f"Missing translation evidence: {identifier}")
        english = translation_html(translation, entry["method"] != methods.NOT, identifier in EXTERNAL,
                                   "The manuscript has no written solution of this cipher: it was lost with the damaged first leaf. "
                                   "The translation follows the reading above, made from the red letters over the signs."
                                   if identifier in PARTIAL_READ else
                                   "The translation follows the verse as printed in the online collection where it was found "
                                   "(aldiwan.net); the Arabic above is the encipherer’s spelling." if external_fragment else
                                   ADJACENT_CONTEXT if identifier in ADJACENT else None,
                                   notes_shown=not (external_fragment or identifier in PARTIAL_READ))   # the fragment carries them
    fragment = ""
    if identifier in PARTIAL_READ or external_fragment or (
            identifier in ADJACENT.keys() | JOINED.keys() | CIPHERTEXT.keys() | PROPOSED and (CORPUS / "writeups" / f"{identifier}.html").is_file()):
        fragment = (CORPUS / "writeups" / f"{identifier}.html").read_text(encoding="utf-8")
    signs = re.search(r"^- Signs: ([0-9]+)", cipher, re.M)
    measure = f" · {signs[1]} cipher signs" if signs else ""
    if identifier in PARTIAL_READ:
        measure = " · {} of {} cipher signs".format(*PARTIAL_READ[identifier])
    from ljs51_key_tables import key_section          # the Key table (tools/ljs51_key_tables.py)
    key = "" if identifier in PARTIAL_READ else key_section(identifier)   # the fragment carries its own key
    sources_num = "04" if key else "03"
    extra_sources = "".join("\n" + li for li in EXTRA_SOURCES.get(identifier, []))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label}</title>
<meta name="description" content="{escape(entry['blurb'], quote=True)}">
<link rel="stylesheet" href="style.css">
</head>
<body id="top" class="nojs">
<!-- site:nav -->
<section class="hero">
<p class="kicker">Penn LJS 51 · cipher {escape(identifier)} · invented alphabet for Arabic · about 1330–1361</p>
<h1>{label}</h1>
<p class="sub">{escape(entry['blurb'])}</p>
<p class="meta">Daniel Bourdeau</p>
</section>
<main>
<div class="callout glance">
<p class="gl-top"><strong>At a glance</strong><span class="gl-res">{entry['stt']}{measure}</span></p>
<dl>
{correspondent_rows(exchange)}
<dt>The document</dt><dd>One cipher in a Mamluk book of ciphers and their answers. The texts date from about 1330–1361; this copy is from the 15th century.</dd>
<dt>Where</dt><dd>University of Pennsylvania, Kislak Center, LJS 51. {escape(location)}</dd>
<dt>The cipher</dt><dd>{f"{signs[1]} signs. " if signs else ""}Invented signs stand for Arabic letters.</dd>
<dt>How the text was obtained</dt><dd>{escape(entry['blurb'])}</dd>
{"".join(f"<dt>{n}</dt><dd>{escape(v)}</dd>" + chr(10) for n, v in GLANCE.get(identifier, ()))}</dl>
</div>
<p><a href="ljs51corpus.html#individual-ciphers">{escape(CASEBOOK_TITLE)} and cipher index</a></p>
<h2><span class="num">01</span> Manuscript and ciphertext</h2>
{figures}
<p>Open the full scans: {scan_links}</p>
{partial_details(identifier, cipher) if identifier in PARTIAL_READ else aligned_details(identifier, cipher) if external_fragment or identifier in ADJACENT.keys() | JOINED.keys() | CIPHERTEXT.keys() else details(identifier, cipher)}
<h2><span class="num">02</span> Reading</h2>
{reading}
{english}
{fragment}
{related}
{key}
<h2><span class="num">{sources_num}</span> Sources</h2>
<p>The corpus transcriptions were made with AI assistance. The source records give the evidence and uncertainties for this cipher.</p>
<ul>
<li><a href="{OPPENN}">University of Pennsylvania manuscript facsimile and metadata</a></li>
<li><a href="{RAW}texts/{cfile}#{selector}">Cipher transcription</a></li>
<li><a href="{RAW}texts/{afile}#{selector}">Arabic transcription and textual evidence</a></li>
{key_link}{extra_sources}
</ul>
<p class="muted">Transcriptions, keys and notes are in <a href="https://github.com/dbourdeau/cyphersolver/tree/main/targets/ljs51corpus">targets/ljs51corpus</a>.</p>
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
    """Replace the generated LJS 51 records in the results ledger (results.json), then rewrite the RESULTS.md tables
    from it. rows: {outcome method: [Markdown table rows]}; they go at the head of their method's section."""
    sys.path.insert(0, str(ROOT / "docs"))
    import _results
    data = _results.load()
    casebook = re.compile(rf"^\*\*(?:The cipher casebook in Penn LJS 51|{re.escape(CASEBOOK_TITLE)})\*\*")
    for section in data["sections"]:
        # every generated cipher row, whatever its label (rows labelled by correspondent used to survive and be re-added)
        section["rows"] = [row for row in section["rows"] if not casebook.match(row["target"])
                           and not (row["target"].startswith("**") and re.search(r"\]\([^)\s]*ljs51-cipher-[\w-]+\.html\)$", row["where"]))]
        for row in section["rows"]:
            for field, value in row.items():
                value = value.replace("the same Arabic couplet in two encipherments, along with its plaintext",
                                      "the same Arabic couplet in tree script and in a separate letter-sign cipher, along with its plaintext")
                row[field] = value.replace("Both encipherments are counted here, outside the casebook tally.",
                                           "This row counts the tree-script encipherment. The letter-sign version has its own result.")
    for method, items in rows.items():
        section = _results.section(data, methods.KEY[method])
        names = _results.fields(section["columns"])
        records = [dict(zip(names, (cell.strip() for cell in item.strip().strip("|").split("|")))) for item in items]
        if any(len(record) != len(names) for record in records):
            raise ValueError(f"A generated row for {method} does not fit its table")
        section["rows"][:0] = records
    _results.save(data)
    _results.sync_results(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images", type=Path, help="Directory containing master/ and signs_v2/")
    parser.add_argument("--articles-only", action="store_true", help="Refresh article bodies and images without changing ledger rows")
    parser.add_argument("--book-translations-only", action="store_true", help="Refresh the 3D viewer's English overlay data")
    args = parser.parse_args()
    if args.images is None:
        parser.error("--images is required to register manuscript passages")
    translation = translation_records()
    ciphers, readings = sections("cipher"), sections("arabic")
    stats = json.loads((CORPUS / "texts" / "stats.json").read_text(encoding="utf-8"))
    open_states = {identifier: state for identifier, state, _ in stats["open"]}
    assert set(ciphers) == set(readings) and len(ciphers) == stats["documents"]
    if args.book_translations_only:
        write_book_translations(ciphers, translation, open_states, args.images)
        return
    # Each entry gives the sender and addressee in the chain transcription,
    # followed by an optional note about a copy, intermediary or uncertain reading.
    correspondents = json.loads((CORPUS / "correspondents.json").read_text(encoding="utf-8"))
    if correspondents.keys() - (ciphers.keys() | EXISTING.keys()):
        raise ValueError("A correspondence entry does not match a cipher")
    WRITINGS.mkdir(exist_ok=True)
    data, links = [], []
    rows = {method: [] for method in (methods.CT, methods.EXT_PT, methods.DECIPH, methods.ADJ_PT, methods.NOT)}
    for identifier, (cipher, cfile) in ciphers.items():
        if identifier in EXISTING:
            continue
        arabic, afile = readings[identifier]
        method, extent, description = classification(identifier, open_states)
        slug = "ljs51-cipher-" + re.sub(r"[^a-z0-9]+", "-", identifier)
        sender, recipient, *_ = correspondents.get(identifier, (None, None))
        label = f"{sender or 'Unknown sender'} → {recipient or 'Unknown recipient'} · cipher {identifier}" if sender or recipient else f"{CASEBOOK_TITLE}, cipher {identifier}"
        location = cipher.splitlines()[0].removeprefix("- Where: ")
        images = sorted({int(image) for image in re.findall(r"image (\d+)", location)})
        assert images and all((DOCS / f"library/detail/0084_{image:04d}.jpg").is_file() for image in images), identifier
        entry = dict(slug=slug, label=label, title=label, year="c. 1330–61", y=1345,
                     place="Syria or Egypt", st=methods.status_class(method, extent),
                     stt=methods.badge(method, extent), method=method, extent=extent,
                     blurb=description, rights="Manuscript images: University of Pennsylvania Libraries, LJS 51, via OPenn")
        data.append(entry)
        figures = manuscript_crops(slug, location, args.images)
        first = re.search(r'data-credit="([^"]+)".*?<img src="([^"]+)".*?<figcaption>(.*?)</figcaption>', figures, re.S)
        entry["lead"] = [first[2], first[3].rstrip("."), first[1]]
        entry["page_credits"] = CREDITED.get(identifier, []) + ([CONTEMPORARY] if method == methods.DECIPH else [])
        (DOCS / f"{slug}.html").write_text(render(entry, identifier, cipher, arabic, cfile, afile, images,
                                                 figures, translation.get(identifier), location,
                                                 correspondents.get(identifier)),
                                           encoding="utf-8", newline="\n")
        note = f"{description} Location: {location.replace('|', ' / ')}."
        rows[method].append(f"| **{label}** | {MANUSCRIPT_DATE} | {LANDED.get(identifier, '1 Dec 2026' if identifier in EXTERNAL else DATE)} | {extent} | {note} | [write-up]({SITE}{slug}.html) |\n")
        links.append((identifier, slug, entry["stt"]))
    if args.articles_only:
        print(f"Enriched {len(data)} individual write-ups")
        return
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
    index += '<p>From and To describe the exchange recorded in the manuscript. Some names and directions are provisional.</p>\n'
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
