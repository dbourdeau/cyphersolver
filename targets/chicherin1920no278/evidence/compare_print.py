"""Compare the 1958 print with the already fitted Warsaw grid. No fit is run."""

import hashlib
from pathlib import Path
import re
import sys
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
FITS = {
    "first": (HERE / "first/try-0.log", "ba44a31f18511637e43f55cdec13722953cefddfb068146675565350cfacf43b"),
    "refit": (HERE / "refit/fit-0.log", "f117a8b1555a1182285ef6313fe03dd2c6a8fe5ca507c36e25d11252c7d8369c"),
}
PRINT_HASH = "a2c0dc922725961c07fc611e5c4e2587e833d829389e6db77b7d95ea2c16a72c"


def body(print_path):
    edition = PdfReader(print_path)
    first, second = [edition.pages[i].extract_text() for i in (369, 370)]
    _, start = first.split("14 февраля 1920 г.\n10-го", maxsplit=1)
    start = "10-го" + start.split("* Печатается с сокращением.", maxsplit=1)[0]
    end = second.split("Чичерин", maxsplit=1)[0]
    # Two OCR readings checked against the visible type. Spacing does not affect the count.
    end = end.replace("окупились", "оказались", 1).replace("1аииыс", "тайные", 1)
    ode, pol = (start + end).split("До нас доходят", maxsplit=1)
    return ode, "До нас доходят" + pol


def letters_only(text, remove_insertions=False):
    if remove_insertions:
        text = re.sub(r"\[[^\]]*\]", "", text)
    return re.sub(r"[^а-яё]", "", text.lower())


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in FITS:
        sys.exit("usage: compare_print.py first|refit DVP_PDF")
    log, log_hash = FITS[sys.argv[1]]
    print_path = Path(sys.argv[2])
    assert hashlib.sha256(print_path.read_bytes()).hexdigest() == PRINT_HASH
    raw = log.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == log_hash
    rows = [line for line in raw.decode("ascii").splitlines()
            if re.fullmatch("[A-Z?]{21}", line)]
    assert len(rows) == 40
    fitted = "".join(rows)
    print(f"Fixed grid: {len(rows)} × 21 = {len(fitted)} positions, "
          f"{len(fitted) - fitted.count('?')} letters and {fitted.count('?')} unknowns")
    ode, pol = body(print_path)
    for name, span in (("Odessa and Keller", ode), ("Ludendorff and Poland", pol),
                       ("Full printed body", ode + pol)):
        literal = len(letters_only(span))
        conservative = len(letters_only(span, remove_insertions=True).translate(
            str.maketrans("", "", "ъь")))
        print(f"{name}: {literal} Cyrillic letters, conservative {conservative} "
              "excluding editorial bracketed words and soft/hard signs")

    anchors = (
        ("Odessa", r"ODESS"),
        ("Keller / Kelley", r"KELL(?:ER|E[IJY])"),
        ("American", r"AMERIKANSK"),
        ("destroyers", r"MINONOS"),
        ("transports", r"TRANSPORT"),
        ("bombarded", r"BOMBARD"),
        ("Ludendorff", r"L(?:IU|YU|U)DENDORF"),
        ("Prussia", r"PRUSS"),
        ("Silesia", r"SILEZ"),
        ("Poznań", r"POZNAN"),
        ("France / French", r"FRAN[CTSZ]"),
        ("German", r"GERMAN"),
        ("press", r"PE(?:CH|TCH)AT"),
        ("underline / emphasize", r"POD(?:CH|TCH|TSCH)ERK"),
        ("Poland, genitive", r"POL(?:SH|SCH)I"),
        ("need", r"NADO"),
        ("Ukraine-like", r"UKRAI"),
        ("Petliura-like", r"(?:PET|SYET)L(?:IU|YU)R"),
        ("creation", r"SOZDANI"),
    )
    for name, pattern in anchors:
        hits = [f"{m.group()}@{m.start() // 21 + 1}:{m.start() % 21 + 1}"
                for m in re.finditer(pattern, fitted)]
        print(f"{name}: {', '.join(hits) if hits else 'no exact stem'}")


if __name__ == "__main__":
    main()
