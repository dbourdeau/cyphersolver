"""Find literal alternatives to two-digit groups in the Hautefort rows."""
from collections import Counter
from code_context import KEYS, streams


def pages():
    data = {}
    for hand, loc, sign in streams():
        # Match 17 to itself only. Break at other codes or unknowns.
        char = "@" if sign == "17" else KEYS[hand].get(sign, "?")
        if (sign.isdigit() and len(sign) > 1 and sign != "17") or len(char) != 1:
            char = "?"
        data.setdefault(loc[0], []).append((hand, loc, sign, char))
    return data


def main():
    data = pages()
    texts = {p: "".join(r[3] for r in rows) for p, rows in data.items()}
    lefts = Counter(texts[page][i-2:i] for page, rows in data.items()
                    for i, (hand, loc, sign, _) in enumerate(rows) if hand and sign == "15")
    print("second hand", lefts)
    assert lefts == {"le": 13, "au": 4, "du": 1, "ns": 1, "sa": 1}
    for width in (6, 8, 10):
        hits = Counter()
        spans = Counter()
        for page, rows in data.items():
            for i, (hand, loc, sign, _) in enumerate(rows):
                if not (sign.isdigit() and len(sign) == 2):
                    continue
                text = texts[page]
                left, right = text[max(0,i-2):i], text[i+1:i+1+width]
                if width == 8 and sign == "15":
                    print(loc, left, right)
                if len(left) < 2 or len(right) < width or "?" in left + right:
                    continue
                spans[hand, sign] += 1
                for p, t in texts.items():
                    for j in range(2, len(t)-width+1):
                        if t[j-2:j] != left:
                            continue
                        for size in range(9):
                            fill = t[j:j+size]
                            if t.startswith(right, j+size) and all(c.isalpha() for c in fill):
                                hits[hand, sign, fill] += 1
                                if width == 8:
                                    print("match", loc, sign, data[p][j][1], repr(fill))
        print(width, "eligible", sum(spans.values()), spans[0, "15"], spans[1, "15"])
        print(width, hits)
        assert {k: n for k, n in hits.items() if k[:2] == (1, "15")} == {(1, "15", "dict"): 5}


if __name__ == "__main__":
    main()
