"""Replay the published numerical key comparisons on BNE RES/261/58."""
import argparse
import itertools
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARGINS = (985, 986, 987, 988, 989, 990, 991, 993, 994, 995)


def grana_excerpt():
    # Right panel of Tomokiyo's habsburg1.png, after Auer p. 162.
    key = dict(enumerate("abcdefghi", start=8))
    for first, consonant in [(31, "b"), (36, "c"), (61, "l"), (66, "m")]:
        key.update({first + i: consonant + v for i, v in enumerate("aeiou")})
    return key


def read_groups():
    groups = []
    for line in (HERE / "transcription.txt").read_text().splitlines():
        if re.match(r"^\d+:", line):
            number, tokens = line.split(":")
            for column, token in enumerate(tokens.split(), 1):
                groups.append((int(number), column, int(token.rstrip("?")), token.endswith("?")))
    return groups


def compare_text(label, documents, strings):
    texts = []
    for document in documents:
        decomposed = unicodedata.normalize("NFD", document.lower())
        texts.append(re.sub("[^a-z]", "", decomposed))
    print(f"{label}: {sum(map(len, texts))} letters")
    for word in strings:
        print(f"  {word}: {sum(t.count(word) for t in texts)}")


def check_other_period_keys(groups):
    balbases = json.loads((HERE.parent / "balbases1677" / "key.json").read_text())
    certain = [number for _, _, number, doubtful in groups if not doubtful]
    counts = Counter(balbases.get(str(number)) for number in certain)
    print("Balbases: mapped, blank, absent:",
          len(certain) - counts[""] - counts[None], counts[""], counts[None])
    for covered, items in itertools.groupby(
        groups, key=lambda group: not group[3] and str(group[2]) in balbases
    ):
        block = list(items)
        if covered and len(block) >= 6:
            output = " ".join(balbases[str(number)] or "·" for _, _, number, _ in block)
            print(f"  L{block[0][0]}:{block[0][1]} {len(block)} groups: {output}")
    print("Balbases pair:", [balbases.get(str(n)) for n in (62, 39)])
    pair_contexts(groups, balbases)
    print("Wesselényi: certain groups in reversed alphabet:",
          sum(1 <= n <= 24 for n in certain), "of", len(certain))


    carpio = json.loads((HERE.parent / "carpio1677" / "texts" / "key_decode.json").read_text())
    covered = [n for n in certain if str(n) in carpio or f"{n} (struck)" in carpio]
    print("Carpio: coverage allowing either stroke state:",
          len(covered), "of", len(certain), "groups;", len(set(covered)), "values")
    for number in (30, 36, 39, 44, 50, 62, 108, 224):
        print(f"  {number}: plain {carpio.get(str(number))}, struck {carpio.get(f'{number} (struck)')}")


    check_carpio_strokes(groups, carpio)


def read_strokes():
    strokes = {}
    for line in (HERE / "strokes.txt").read_text().splitlines():
        if line[:1].isdigit():
            number, _, marks = line.partition(":")
            strokes[int(number)] = marks.split()
    return strokes


def check_carpio_strokes(groups, key):
    strokes = read_strokes()
    counts = Counter()
    for line, block in itertools.groupby(groups, key=lambda group: group[0]):
        groups_on_line = list(block)
        marks = strokes.get(line, ["?"] * len(groups_on_line))
        literal = []
        for (_, _, number, doubtful), mark in zip(groups_on_line, marks, strict=True):
            plain, struck = str(number), f"{number} (struck)"
            both = (key.get(plain), key.get(struck))
            if doubtful or mark == "?":
                if not doubtful and any(both):
                    counts["upper_bound"] += 1
                literal.append(f"[{number}?]")
                continue
            value = key.get(struck if mark == "x" else plain)
            counts["scored"] += 1
            counts["actual_hits"] += value is not None
            counts["either_hits"] += any(both)
            counts["upper_bound"] += value is not None
            literal.append(value if value is not None else f"[{number}{mark}]")
        if line in strokes:
            print(f"  L{line}: {' '.join(literal)}")
    print("Carpio, conditioning on visible strokes:", dict(counts))


def pair_contexts(groups, key):
    if not all(str(number) in key for number in (62, 39)):
        return
    for i, (first, second) in enumerate(zip(groups, groups[1:])):
        if first[0] != second[0] or first[2:] != (62, False) or second[2:] != (39, False):
            continue
        context = groups[max(0, i - 2):i + 4]
        literal = [("?" if doubtful else (key.get(str(number), f"[{number}]") or "·"))
                   for line, _, number, doubtful in context if line == first[0]]
        print(f"  L{first[0]}:{first[1]} pair context: {' '.join(literal)}")


def check_numeric_tables(groups):
    strokes = read_strokes()
    gaps = [(line, column, number)
            for line, column, number, doubtful in groups
            if not doubtful and line in strokes and strokes[line][column - 1] == "."]
    print("Uncrossed positions:", gaps)
    gap_numbers = {number for _, _, number in gaps}
    print("Crossed occurrences of those same numbers:",
          [(line, column, number) for line, column, number, doubtful in groups
           if not doubtful and number in gap_numbers and line in strokes
           and strokes[line][column - 1] == "x"])
    for target in ("monterrey1674", "ronquillo1675", "condestable1675",
                   "dorffler1682", "charles1677"):
        source = HERE.parent / target / "key.tsv"
        key = {}
        for line in source.read_text().splitlines():
            fields = line.split("\t")
            if len(fields) >= 2 and fields[0].isdigit():
                key[fields[0]] = fields[1]

        def covered(group):
            return not group[3] and str(group[2]) in key

        print(f"{target}: {sum(map(covered, groups))} certain groups have an entry")
        print("  62 39 / 59 129 104 / 224:",
              [key.get(str(n)) for n in (62, 39, 59, 129, 104, 224)])
        blocks = [list(block) for present, block in itertools.groupby(groups, covered) if present]
        longest = max(blocks, key=len)
        line, column = longest[0][:2]
        literal = " ".join(key[str(number)] or "·" for _, _, number, _ in longest)
        print(f"  Longest run (L{line}:{column}, {len(longest)} groups): {literal}")
        pair_contexts(groups, key)
        print("  Uncrossed values:", [key.get(str(number)) for _, _, number in gaps])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quijote", type=Path, help="Project Gutenberg pg2000.txt, UTF-8")
    args = parser.parse_args()
    key = grana_excerpt()
    groups = read_groups()
    numbers = [n for _, _, n, _ in groups]
    hits = [n for n in numbers if n in key]
    print(f"Grana excerpt: {len(hits)}/{len(numbers)} groups, {len(set(hits))} distinct values")
    # The existing transcription preserves physical line endings, not word boundaries.
    runs = []
    for covered, items in itertools.groupby(groups, key=lambda item: item[2] in key):
        block = list(items)
        if covered and len(block) >= 3:
            run = "".join(key[n] for _, _, n, _ in block)
            print(f"  L{block[0][0]}:{block[0][1]} {run}")
            runs.append(run)
    pairs = [groups[i][:2] for i in range(len(numbers) - 1) if numbers[i:i + 2] == [62, 39]]
    print("Grana le-co:", pairs)
    pair_contexts(groups, {str(number): value for number, value in key.items()})
    low = [g for g in groups if g[2] < 100]
    print(f"Cg.52 below both series: {len(low)}, including {sum(not g[3] for g in low)} certain")
    print("Cg.51 above 188:", [(l, c, n) for l, c, n, _ in groups if n > 188])
    print("Cg.51 title 154:", [(l, c) for l, c, n, _ in groups if n == 154])

    check_other_period_keys(groups)
    check_numeric_tables(groups)

    texts = []
    for number in MARGINS:
        path = HERE.parent / "balbases1677" / "read" / f"R{number}.txt"
        margin = path.read_text().split("# margin decipherment (contemporary)\n")[1]
        texts.append(re.sub(r"\[[^\]]*\]", "", margin))
    compare_text("Ten Balbases margins", texts, [*runs, "leco"])
    if args.quijote:
        source = args.quijote.read_text(encoding="utf-8-sig")
        body = re.search(r"^\*\*\* START OF[^\n]+\n(.*?)^\*\*\* END OF", source, re.M | re.S)
        if body is None:
            parser.error("Could not find the Gutenberg start and end marker lines")
        compare_text("Don Quijote", [body[1]], [*runs, "leco"])


if __name__ == "__main__":
    main()
