"""Score pinned Hong assignments on the numbered Sa Yintu clear/cipher pair."""
import csv
from pathlib import Path
import random
import re

HERE = Path(__file__).resolve().parent
INPUT = HERE / "inputs"
MARKER = "3163"


def read_table(name):
    with (INPUT / name).open(encoding="utf-8") as handle:
        reader = csv.DictReader((line for line in handle if not line.startswith("#")), delimiter="\t")
        return list(reader)


def groups(wire):
    raw = "".join((INPUT / f"sa_{wire}_rows.txt").read_text(encoding="utf-8").split())
    if len(raw) % 4 or not re.fullmatch(r"[0-9]+", raw):
        raise ValueError(f"Cipher stream {wire} does not consist of four-digit codes.")
    return [raw[pos:pos + 4] for pos in range(0, len(raw), 4)]


def fixed_map():
    evidence = {}
    sources = [
        ("t331", "hong_t331.tsv", "reading", "C"),
        ("7150", "hong_h1.tsv", "char", "A"),
    ]
    for source, file, column, grade in sources:
        for row in read_table(file):
            if row["grade"] == grade and len(row[column]) == 1:
                by_value = evidence.setdefault(row["code"], {})
                by_value.setdefault(row[column], set()).add(source)
    collisions = {code: by_value for code, by_value in evidence.items() if len(by_value) > 1}
    strict = {
        code: (char, names)
        for code, by_value in evidence.items()
        if len(by_value) == 1
        for char, names in by_value.items()
    }
    return strict, collisions


def render(mapping, text):
    return "".join(mapping.get(code, "□") for code in text)


def main():
    strict, collisions = fixed_map()
    key = {code: char for code, (char, _) in strict.items()}
    clear = (INPUT / "sa_2199_clear.txt").read_text(encoding="utf-8").strip()
    code2199, code2049 = groups("2199"), groups("2049")
    if (len(code2199), len(code2049), len(clear)) != (23, 56, 23):
        raise ValueError("Unexpected source lengths.")
    if code2199[0] != MARKER or code2049[0] != MARKER:
        raise ValueError("The common public marker is missing.")
    prior = dict(zip(code2199, clear))
    body = list(zip(code2199[1:], clear[1:]))
    evidenced = [(code, expected) for code, expected in body if code in key]
    exact = [(code, expected) for code, expected in evidenced if key[code] == expected]
    matched_sources = [strict[code][1] for code, _ in exact]
    two_sources = len(set().union(*matched_sources)) >= 2 and len(exact) >= 2

    order = sorted(key)
    values = [key[code] for code in order]
    rng = random.Random(71552199)
    null = []
    for _ in range(4999):
        shuffled = dict(zip(order, rng.sample(values, len(values))))
        null.append(sum(shuffled[code] == expected for code, expected in evidenced))
    at_least = sum(score >= len(exact) for score in null)
    passed = len(exact) >= 4 and two_sources and max(null) < len(exact)

    print(f"Strict key: {len(key)} codes, {len(collisions)} conflicting codes excluded.")
    if collisions:
        print("Excluded:", ", ".join(
            f"{code} " + "/".join(sorted(choices)) for code, choices in sorted(collisions.items())
        ))
    print("2199 before any merge (3163 excluded from body score)")
    print("pos\tcode\tperiod clear\tstrict Hong\tprior source\tstatus")
    for position, (code, expected) in enumerate(zip(code2199, clear), 1):
        actual, sources = strict.get(code, ("□", set()))
        status = "marker" if position == 1 else (
            "uncovered" if not sources else "exact" if actual == expected else "conflict"
        )
        print(position, code, expected, actual, ",".join(sorted(sources)), status, sep="\t")
    print(f"2199: {len(exact)}/22 exact, {len(evidenced)}/22 covered; null max {max(null)}; "
          f"{at_least}/4999 reach observed; adjusted p={(1 + at_least) / 5000:.4f}; "
          f"distinct donor wires={two_sources}; threshold pass={passed}.")
    print("2049 old 2199-only projection:", render(prior, code2049))
    print("2049 strict Hong-only projection:", render({**key, MARKER: "洪"}, code2049))
    print("2049 combined projection:", render({**key, **prior}, code2049))
    print("2049 additions only (projected, no running clear reference)")
    additions = [(pos, code) for pos, code in enumerate(code2049, 1) if code in key and code not in prior]
    for pos, code in additions:
        print(pos, code, key[code], ",".join(sorted(strict[code][1])), sep="\t")
    print(f"2049: {sum(code in prior for code in code2049)} prior + {len(additions)} added positions (of 56).")
    for code in sorted(prior.keys() & key.keys()):
        if prior[code] != key[code]:
            print("Source collision:", code, f"Sa 2199={prior[code]}", f"Hong={key[code]}",
                  "2049 positions", [i for i, c in enumerate(code2049, 1) if c == code])


if __name__ == "__main__":
    main()
