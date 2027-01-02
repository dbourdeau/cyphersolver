"""Trace the editorial words against the merged sign sequence, without scoring a recovery."""

import argparse
import csv
import io
import difflib
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
WORD = re.compile(r"\[\?[^\]]+\]|[^\W\d_]+(?:-[^\W\d_]+)*")
RANGES = (("I continuation", 5, 9), ("II", 10, 14), ("III", 15, 23))
CLERK = {
    "206": "Capitain", "236": "Commendant", "240": "Compagnien", "241": "Compagnien",
    "246": "Conjunction", "312": "Dorsten", "313": "Dorsten", "368": "Feindts",
    "406": "Franckfurth", "438": "guarnison", "439": "guarnison", "456": "General",
    "552": "Hulf", "706": "Capitain", "746": "Obristen", "747": "Obristen",
    "754": "Ordre", "774": "Paderborn", "775": "Paderborn", "790": "Pferdt",
    "798": "Pferdt", "850": "Rath", "856": "Reuterey", "860": "Regiment",
    "861": "Regiment", "882": "Rehnen", "904": "Ruden", "905": "Ruden",
    "974": "Stücke", "1060": "Volck", "1061": "Volck",
    "XX": "Werlen", "B": "Cosfelt", "D": "Lipstat", "hook": "Lipstad",
}


def read(relative):
    with (ROOT / relative).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def norm(value):
    letters = unicodedata.normalize("NFKD", value.casefold())
    return "".join(c for c in letters if c.isalpha()).translate(str.maketrans("jv", "iu"))


def position_word(group):
    page, line = int(group["img"]), int(group["line"])
    token = group["edited"]
    # The clerk cancelled Brackel around the insertion 904, still visible in the cipher file.
    if (page, line) == (17, 14) and int(group["pos"]) in {1, 2, 3, 5, 6, 7}:
        return "", False
    if token == "?":
        return "~", True
    if token in {"[‡]", "[+]", "[del]", "[17]"}:
        return "", False
    if not token.startswith("<"):
        basis = group["basis"].casefold()
        uncertain = "[" in token or bool(re.search(r"context|expected|resembles|looks like|plausible|lightly|uncertain", basis))
        return norm(token), uncertain
    sign = token[1:-1].rstrip("?")
    token = CLERK.get(sign)
    if token is None:
        return "~", True
    token = {
        (10, "860"): "Regiments", (10, "240"): "Compagnie", (5, "240"): "Compagnie",
        (19, "240"): "Compagnie", (23, "974"): "Stück", (20, "974"): "Stück",
    }.get((page, sign), token)
    uncertain = sign in {"XX", "882"} or (page, sign) in {
        (20, "974"), (22, "850"),
    } or (page, line, sign) == (22, 3, "790")
    return norm(token), uncertain


def audit(first, last, edition, groups):
    words = [(page, token) for page in range(first, last + 1) for token in WORD.findall(edition[page])]
    expected = []
    word_indices = []
    for i, (_, token) in enumerate(words):
        value = norm(token)
        expected.extend(value)
        word_indices.extend([i] * len(value))
    actual = []
    sources = []
    for group in groups:
        if first <= int(group["img"]) <= last:
            value, uncertain = position_word(group)
            actual.extend(value)
            sources.extend([(group, uncertain)] * len(value))
    # Word 'verordnet' starts at the end of 0004. The 0005–0009 window starts at 'ordnet'.
    if first == 5:
        expected, word_indices = expected[3:], word_indices[3:]
    flags = {i: {"marked in edition"} for i, (_, token) in enumerate(words) if token.startswith("[?")}
    for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, expected, actual, autojunk=False).get_opcodes():
        if tag == "equal":
            for a, b in zip(range(a0, a1), range(b0, b1)):
                if sources[b][1]:
                    group = sources[b][0]
                    locus = f"{int(group['img']):04d}.{int(group['line']):02d}.{int(group['pos'])}"
                    flags.setdefault(word_indices[a], set()).add(f"uncertain group at {locus}")
        elif a0 < a1:
            mismatch = "".join(expected[a0:a1]) + " / " + ("".join(actual[b0:b1]) or "∅")
            for i in set(word_indices[a0:a1]):
                flags.setdefault(i, set()).add(f"alignment difference {mismatch}")
        elif a0 < len(word_indices):
            flags.setdefault(word_indices[a0], set()).add(f"extra group {''.join(actual[b0:b1])}")
    return [(*word, "; ".join(sorted(flags.get(i, [])))) for i, word in enumerate(words)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the audit table")
    args = parser.parse_args()
    edition = {int(r["image"]): r["german"] for r in read("readings/editorial-pages.tsv")}
    groups = read("verification/agreement.tsv")
    settled = {(int(r["image"]), r["word"]) for r in read("verification/image-check.tsv")}
    out = io.StringIO()
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(("text", "image", "editorial_word", "flags"))
    for label, first, last in RANGES:
        assessed = audit(first, last, edition, groups)
        flags = sum(bool(row[2]) for row in assessed)
        print(f"{label}: {flags} flags in {len(assessed)} editorial word places")
        for page, word, flag in assessed:
            # A flag on an unmarked word must have been settled on the image (verification/image-check.tsv).
            assert not flag or word.startswith("[?") or {(page, word), (page - 1, word)} & settled, (page, word, flag)
            writer.writerow((label, f"{page:04d}", word, flag))
    target = ROOT / "verification/word-audit.tsv"
    if args.write:
        target.write_bytes(out.getvalue().encode("utf-8"))
    else:
        assert target.read_bytes() == out.getvalue().encode("utf-8")
