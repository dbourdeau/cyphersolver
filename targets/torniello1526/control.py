"""Control: how many places fit the word's repeat pattern? The 11 signs repeat as A B C D B E F G H C B (sign 2 = 5 = 11,
sign 3 = 10, six signs once). Test every 11-letter Italian municipality name in comuni_11.tsv (ISTAT list) against that
pattern, and against the three looser patterns that a single misjudged repeat would give.
Run: python control.py"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [r.split("\t") for r in (HERE / "comuni_11.tsv").read_text(encoding="utf-8").splitlines()
        if r and not r.startswith("#") and not r.startswith("letters")]


def shape(w):
    seen = {}
    return tuple(seen.setdefault(c, len(seen)) for c in w)


tests = {
    "as written (2=5=11, 3=10)": "ABCDBEFGHCB",
    "if sign 11 differs": "ABCDBEFGHCI",
    "if sign 10 differs": "ABCDBEFGHIB",
    "if sign 5 differs": "ABCDEFGHICB",
}
print(f"{len(rows)} names of 11 letters")
for label, pat in tests.items():
    hits = sorted({f"{n} ({p})" for w, n, p in rows if shape(w) == shape(pat)})
    print(f"{label}: {len(hits)} match(es): {', '.join(hits) if hits else '-'}")
