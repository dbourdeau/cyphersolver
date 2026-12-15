"""Verify selected references against the 2025 inventory and emit TSV on stdout."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

# PDF page, filza, entry, footnote, separate cipher leaf (or -), scope, qualification
SELECTION = """
390 19 197 52 - letter attributed-undated
391 19 212 57 432 postscript tentative-attachment
391 19 219 59 - passage dated
392 19 240 66 - incomplete missing-addressee
393 19 253 71 - passage dated
393 19 256 72 - passage dated
393 19 263 75 546 addition dated
393 19 265 76 555 addition dated
394 19 269 79 562 section probable-attachment
394 19 267 77 - letter dated
394 19 268 78 - letter dated
423 22 32 7 74 addition dated
446 24 55 15 - letter dated
446 24 56 16 - letter date-from-decipherment
426 22 71 23 - letter held-to-4-April
"""
DIGEST = "361858e097e8169dc30ba1530a1eadbb665180d4af23f7d5bbc1c5aac2d7c838"


def rows(pdf):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the III* PDF linked in README.md")
    raw = subprocess.check_output(
        ["pdftotext", "-raw", str(pdf), "-"], encoding="utf8"
    )
    pages = re.sub(r"(?<=[a-z])-\n(?=[a-z])", "", raw).split("\f")
    for spec in SELECTION.strip().splitlines():
        page, filza, item, note, leaf, scope, status = spec.split()
        text = pages[int(page) - 1]
        entry = re.search(
            rf"^{item}\. \[?Galeotto dei Medici, oratore fiorentino presso il pontefice\]?{note}\n"
            r"\[?Roma\]?, ([^,]+1522\]?), cc?\. ([\d-]+)$", text, re.M
        )
        foot = re.search(rf"^{note}\n(.*?)(?=^\d+(?:\. |\n)|\Z)", text, re.M | re.S)
        if not entry or not foot:
            raise ValueError(spec)
        date, dispatch = entry.groups()
        body = " ".join(foot[1].split())
        if leaf != "-" and not body.startswith(f"A c. {leaf} "):
            raise ValueError(body)
        clear = re.search(
            r"(?:[Aa]lle cc?\.|[Aa] c\.) ([0-9r-]+) vi è (?:il testo decifrato|la relativa decifrazione)"
            r"|(?:decifrazione|testo decifrato) (?:si trova )?a c\. ([0-9r-]+)", body
        )
        if not clear or not re.search(r"\bcifr", body):
            raise ValueError(body)
        yield (date.replace("\n", " "), filza, item, dispatch,
               dispatch if leaf == "-" else leaf, clear[1] or clear[2],
               scope, status, page, note)


if __name__ == "__main__":
    print("entry_date filza item dispatch cipher_location decipherment scope qualification pdf_page note".replace(" ", "\t"))
    for row in rows(Path(sys.argv[1])):
        print(*row, sep="\t")
