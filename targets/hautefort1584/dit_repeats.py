"""Look for earlier literal sequences after every first-hand two-digit group."""
from collections import Counter
from dict_code import pages


def main():
    rows = [row for page in pages().values() for row in page if row[0] == 0]
    text = "".join(r[3] for r in rows)
    totals = Counter()
    hits = Counter()
    for i, (_, loc, code, _) in enumerate(rows):
        if len(code) != 2 or not code.isdigit():
            continue
        totals[code] += 1
        for skip in (0, 1):
            if skip and text[i+1:i+2] not in ("@", "e"):
                continue
            start = i + 1 + skip
            end = start
            while (end < len(text) and text[end].isalpha()
                   and text[start:end+1] in text[:i]):
                end += 1
            match = text[start:end]
            if not skip:
                for width in (6, 7, 8):
                    if len(match) >= width:
                        hits[code == "15", width] += 1
            if len(match) >= 6 or code == "15":
                earlier = rows[text.rfind(match, 0, i)][1] if match else "-"
                print(loc, code, "skip", skip, repr(match), earlier)
    print(totals, sum(totals.values()))
    print(hits)


if __name__ == "__main__":
    main()
