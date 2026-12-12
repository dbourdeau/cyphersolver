"""Run from the target folder with PYTHONPATH=../.. and numpy installed."""

from pathlib import Path
import subprocess
import tempfile
import random
import argparse
from lang import lm

text = Path("tr/karabacek19.txt").read_text()
control = (
    "بسم الله الرحمن الرحيم من عبد الله الى اخيه محمد بن علي سلام عليك فاني احمد اليك الله الذي لا اله الا هو "
    "اما بعد فقد وصل كتابك الي وفهمت ما ذكرت فيه من امر الارض وقد كتبت الى العامل في ذلك فاذا اتاك كتابي فابعث الي بخبرك والسلام عليك ورحمة الله وبركاته"
)
rows = [line.split()[1:] for line in text.splitlines()]
length = sum(s not in ("|", "...") for row in rows for s in row)
cut = next(
    i + 1
    for i in range(len(control))
    if len(control[: i + 1].replace(" ", "")) == length
)
plain = lm.norm_arabic(control[:cut])
print(length, plain)
parser = argparse.ArgumentParser()
parser.add_argument("--loops", choices=["ar-mamluk", "ar-jahiz"])
args = parser.parse_args()
model = lm.load(args.loops or "ar-mamluk", order=4, spaces=True)
alpha = model.alpha


def search(rows, fixed, runs=32, steps=25000, quiet=False):
    names = list(fixed) + sorted(set(sum(rows, [])) - set(fixed) - {"?", "..."})
    assert len(names) <= len(alpha)
    values = list(fixed.values()) + [x for x in alpha if x not in fixed.values()]
    assert len(values) == len(alpha)
    grams = [
        row[i : i + 4]
        for row in rows
        for i in range(len(row) - 3)
        if not set(row[i : i + 4]) & {"?", "..."}
    ]
    inp = [len(alpha), len(fixed), len(grams), runs, steps] + [
        alpha.index(x) for x in values
    ]
    inp += [names.index(x) for gram in grams for x in gram]
    out = subprocess.check_output(
        [exe, table], text=True, input=" ".join(map(str, inp))
    )
    results = []
    for line in out.splitlines():
        score, *key = line.split()
        mapping = dict(zip(names, (alpha[int(x)] for x in key)))
        results.append((float(score), mapping))
    results.sort(key=lambda x: -x[0])
    score, key = results[0]
    decoded = "/".join("".join(key.get(x, "?") for x in row) for row in rows)
    if quiet == "key":
        return key
    if quiet:
        return score
    print(len(grams), score, decoded)
    print(
        "top 5",
        " ".join(
            x + "=" + "".join(k[x] for _, k in results[:5]) for x in names[len(fixed) :]
        ),
    )
    return decoded


with tempfile.TemporaryDirectory() as tmp:
    exe, table = Path(tmp) / "run", Path(tmp) / "table"
    subprocess.run(
        ["g++", "-O3", "-std=c++17", "join_search.cpp", "-o", exe], check=True
    )
    model.lp.tofile(table)
    cipher = {ch: str(i) for i, ch in enumerate(alpha)}

    def test(anchors):
        result = search(
            [[cipher[x] for x in plain]], {cipher[x]: x for x in " " + anchors}
        )
        print("correct", sum(a == b and a != " " for a, b in zip(plain, result)))

    test("")
    test("وعلكادتز")

    # Split after the same sign counts and mask the seven bare question marks.
    stream = iter(plain)
    split = []
    for row in rows:
        part = []
        for s in row:
            if s == "|":
                continue
            if s == "...":
                part.append("?")
                continue
            x = next(stream)
            while x == " ":
                part.append(cipher[x])
                x = next(stream)
            part.append(cipher[x] if s != "?" else "?")
        split.append(part)
    result = search(split, {cipher[" "]: " "})
    truth = "/".join(
        "".join(alpha[int(x)] if x != "?" else "?" for x in row) for row in split
    )
    print(
        "split correct",
        sum(a == b and a in alpha[1:] for a, b in zip(truth, result)),
        "of",
        sum(x in alpha[1:] for x in truth),
    )
    if args.loops:
        sample = [[s.rstrip("?-+:") or "?" for s in row] for row in rows]
        free = {"|": " "}
        for variant in ("drawing", "narrow", "reader9", "reader9-narrow"):
            trial = [row[:] for row in sample]
            if "reader9" in variant:
                # Old line 10, positions 7-12, first alternatives, comb kept distinct.
                assert trial[16][-8:] == list("BIXBVUB|")
                trial[16][-8:] = list("BOXBNK|")
            if "narrow" in variant:
                for line in [12, 16, 17]:
                    row = trial[line - 1]
                    i = row.index("|", 0, len(row) - 1) if line != 17 else 5
                    assert row[i] == "|" and row[i + 1] == "B"
                    row[i + 1] = "G"
            print(variant)
            search(trial, free)
            masked = [row[:] for row in trial]
            for row in masked:
                for j in range(len(row) - 1):
                    if row[j] in ("B", "G") and row[j + 1] == "T":
                        row[j : j + 2] = ["?", "?"]
            key = search(masked, free, quiet="key")
            print("mask BT", "".join(key.get(x, "?") for x in "BTDOKEG"))
            for omitted in [
                {1, 2, 10, 11, 16},
                {12, 16, 17},
                {10, 11},
                {7},
                {11},
                {12},
                {14},
                {16},
                {17},
            ]:
                part = [row for i, row in enumerate(trial, 1) if i not in omitted]
                key = search(part, free, quiet="key")
                print(
                    "omit",
                    sorted(omitted),
                    "BTDOKEG",
                    "".join(key.get(x, "?") for x in "BTDOKEG"),
                    "/".join(
                        "".join(key.get(x, "?") for x in trial[i - 1])
                        for i in sorted(omitted)
                    ),
                )
        raise SystemExit
    for marks in [False, True]:
        print("keep marks", marks)
        sample = [
            [(s.rstrip("?") if marks else s.rstrip("?-+:")) or "?" for s in row]
            for row in rows
        ]
        free = {"|": " "}
        base = free | dict(zip("ABKOTY", "عوكلاز"))
        full = base | {"Q+" if marks else "Q": "د", "X-" if marks else "X": "ت"}
        for anchors in [free, base, full]:
            search(sample, anchors)
        # Omit the complete lines on which Karabacek proposed the cup readings.
        other = [row for i, row in enumerate(sample, 1) if i not in (1, 5, 7)]
        for anchors in [free, full]:
            search(other, anchors)
        if marks:
            continue
        rng = random.Random(2832)
        scores = []
        for trial in range(100):
            shuffled = []
            for row in sample:
                tokens = [x for x in row if x not in ("|", "?", "...")]
                if trial:
                    rng.shuffle(tokens)
                it = iter(tokens)
                shuffled.append(
                    [x if x in ("|", "?", "...") else next(it) for x in row]
                )
            scores.append(search(shuffled, free, quiet=True))
        print(
            "pooled free",
            scores[0],
            "shuffles at least as good",
            sum(s >= scores[0] for s in scores[1:]),
            "of 99",
            flush=True,
        )
        print(
            "reversed",
            search([row[::-1] for row in sample], free, quiet=True),
            flush=True,
        )
        # Keep all group edges. Permute interior signs within each group.
        rng = random.Random(2832)
        inside = []
        for trial in range(99):
            shuffled = []
            for row in sample:
                out = row[:]
                start = 0
                for end in range(len(row) + 1):
                    if end == len(row) or row[end] in ("|", "?", "..."):
                        if end - start >= 4:
                            middle = row[start + 1 : end - 1]
                            rng.shuffle(middle)
                            out[start + 1 : end - 1] = middle
                        start = end + 1
                shuffled.append(out)
            inside.append(search(shuffled, free, quiet=True))
        print(
            "interiors at least as good", sum(s >= scores[0] for s in inside), "of 99"
        )
        for line in range(len(sample)):
            if sample[line] == ["..."]:
                continue
            subset = sample[:line] + sample[line + 1 :]
            key = search(subset, free, quiet="key")
            print(
                "omit",
                line + 1,
                "".join(key.get(x, "?") for x in "BTDOKE"),
                "".join(key.get(x, "?") for x in sample[line]),
            )
