"""Candidate checks for catalogue 11217 (SWET, p. 107 lower).

No reading is asserted: this prints the indicator labels and the first 100
characters of candidate decodes for the known SWET orders and framings.
Run from anywhere: python targets/kopp1921no327m/check_swet.py
"""
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
SWET = HERE.parent / "swet1921"


def load_rows(path):
    return list(csv.DictReader(path.read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


def transcription():
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        for tok in line.split():
            if tok == "4...":
                tok = "4????"
            out.append(tok)
    return out


def main():
    key = {r["pair"]: r["text"] for r in load_rows(SWET / "key.tsv")}
    rows = load_rows(SWET / "pool.tsv") + load_rows(SWET / "pool_added.tsv")
    orders = {r["code"]: list(map(int, r["order"].split())) for r in rows}
    orders["056"] = [4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]
    o57 = [13, 19, 21, 10, 14, 20, 5, 2, 15, 6, 11, 1, 3, 12, 0, 4, 7, 17, 16, 9, 22, 18, 8]
    orders["057"] = o57
    orders["057b"] = o57[:-3] + [18, 22, 8]
    orders["053a"] = [1, 8, 4, 6, 12, 7, 13, 16, 0, 9, 10, 3, 2, 5, 14, 17, 11, 15, 18]

    digit = {x: str(i) for i, row in enumerate((SWET / "decimal.txt").read_text(encoding="utf-8").splitlines())
             for x in row.split()}

    def label(s):
        return digit.get(s[:2], "?") + digit.get(s[2:4], "?") + s[4]

    g = transcription()
    body = [x for i, x in enumerate(g) if i not in (0, 25, 51)]
    early = "".join(x[2] if len(x) > 2 and x[2].isdigit() else "?" for x in body[:10])
    print("early digits:", early, "labels:", label(early[:5]), label(early[5:]))
    for name, pair in (("before last raw group", (g[49], g[50])), ("last two body groups", (g[48], g[49]))):
        print(name, pair, "labels:", label(pair[0]), label(pair[1]))

    def decode(order, fill, drop):
        w = len(order)
        chunks = []
        for idx, x in enumerate(body):
            chunks.append(x[:2] + x[3:] if idx < 10 else x)
        if drop == "last2":
            chunks = chunks[:-2]
        elif drop == "beforelast":
            chunks = chunks[:-3] + chunks[-1:]
        stream = "".join(chunks)
        if fill:
            stream = stream[:-fill]
        if len(stream) % 2:
            return None
        n = len(stream)
        row = ["?"] * n
        pos = 0
        for col in order:
            for idx in range(col, n, w):
                row[idx] = stream[pos]
                pos += 1
        if pos != n:
            return None
        out = []
        for i in range(0, n, 2):
            p = row[i] + row[i + 1]
            out.append("?" if "?" in p else key.get(p, "?"))
        return "".join(out)

    for code in sorted(orders):
        best = None
        for drop in ("beforelast", "last2", "none"):
            for fill in range(6):
                s = decode(orders[code], fill, drop)
                if s:
                    best = (drop, fill, s)
                    break
            if best:
                break
        if best:
            print(code, best[0], best[1], best[2][:100])


if __name__ == "__main__":
    main()
