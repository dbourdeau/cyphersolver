#!/usr/bin/env python3
"""Replay all 196 positions in the photographed face using the original cold key."""
from collections import Counter
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
COLD = HERE / "frozen" / "cold"
EVIDENCE = HERE / "evidence"
POSITIONS = HERE / "positional.tsv"

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "frozen/cold/INDEPENDENT_KEY.tsv",
    "transcription": "frozen/cold/COLD.txt",
    "reading": "reading.txt",
}
TOKEN = re.compile(r"\[[^\]]*\]|[^\W\d_]+(?:-\n[^\W\d_]+)?")
INK = re.compile(r"[a-z0-9\[\]?]")
CARRIES = {1, 2, 5, 8, 11}
BOUNDARIES = {
    4: (("c37",), ("c", "37")),
    9: (("59c29fc3",), ("59c29", "fc3")),
    10: (("bcb", "c9c3"), ("bcbc9c3",)),
    12: (("n42", "[c8]5c3", "nc9cf83"), ("n42[c8]5c3", "nc9c", "f83")),
    13: (("g2", "9[?]542p5c3"), ("g29[?]542p5c3",)),
    14: (("79i74", "c"), ("79i74c",)),
    18: (("cd72p83",), ("c", "d72p83")),
}


def tsv(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def frozen_key():
    return {r["glyph"]: r["reading"] for r in tsv(COLD / "INDEPENDENT_KEY.tsv")}


def fold(text):
    return "".join(letter for letter in unicodedata.normalize("NFD", text.lower())
                   if "a" <= letter <= "z")


def glyphs(text):
    return "".join(INK.findall(text))


def ink_positions():
    text = (COLD / "COLD.txt").read_text(encoding="utf-8")
    positions = []
    for row, line in enumerate(text.splitlines(), 1):
        parts = [ink for token in line.split() if (ink := glyphs(token))]
        if row in BOUNDARIES:
            before, after = BOUNDARIES[row]
            assert "".join(before) == "".join(after)
            matches = [i for i in range(len(parts)) if tuple(parts[i:i + len(before)]) == before]
            assert len(matches) == 1, (row, parts)
            i = matches[0]
            parts[i:i + len(before)] = after
        if row - 1 in CARRIES:
            previous_row, previous_word = positions.pop()
            positions.append((f"{previous_row}-{row}", previous_word + parts.pop(0)))
        positions.extend((str(row), part) for part in parts)
    assert "".join(cipher for _, cipher in positions) == glyphs(text)
    return positions


def derive():
    base = (EVIDENCE / "editorial-es.txt").read_text(encoding="utf-8")
    words = list(TOKEN.finditer(base))
    spans = ink_positions()
    wire = tsv(EVIDENCE / "wire-alignment.tsv")
    assert len(words) == len(spans) == len(wire) == 196
    key = frozen_key()
    assert len(key) == 17
    table = []
    pieces = []
    end = 0
    for i, ((row, cipher), token, ref) in enumerate(zip(spans, words, wire), 1):
        prior = token.group().replace("-\n", "")
        cold = "".join(key.get(sign, "?") for sign in cipher)
        status = "editorial hole" if prior.startswith("[") else "exact" if cold == fold(prior) else "cold mismatch"
        assert (str(i), row, cipher, cold, prior) == (
            ref["id"], ref["row"], ref["cipher"], ref["frozen output"], ref["edited"]
        ), f"coordinator alignment disagreement at position {i}"
        ref_status = "check" if status == "cold mismatch" else status
        assert ref_status == ref["comparison"], (i, status)
        strict = f"[{prior}]" if status == "cold mismatch" else prior
        pieces.append(base[end:token.start()])
        pieces.append(f"[{token.group()}]" if status == "cold mismatch" else token.group())
        end = token.end()
        table.append((i, row, cipher, cold, prior, strict, status))
    pieces.append(base[end:])
    stream = io.StringIO()
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(("id", "row", "cipher", "cold", "prior_es", "strict_es", "status"))
    writer.writerows(table)
    return "".join(pieces), stream.getvalue(), table


def label(r):
    return f"w{int(r['id']):03d} r{r['row']}"


def mechanical():
    key = frozen_key()
    return [(label(r), [[(sign, key.get(sign)) for sign in r["cipher"]]])
            for r in tsv(POSITIONS)]


def reading():
    return {label(r): r["strict_es"] if r["status"] == "exact" else "[…]"
            for r in tsv(POSITIONS)}


def main():
    strict, table, rows = derive()
    counts = Counter(r[-1] for r in rows)
    assert counts == {"exact": 123, "editorial hole": 34, "cold mismatch": 39}
    if sys.argv[1:] == ["--write"]:
        (HERE / "reading.txt").write_text(strict, encoding="utf-8")
        POSITIONS.write_text(table, encoding="utf-8")
        return
    assert not sys.argv[1:]
    assert strict == (HERE / "reading.txt").read_text(encoding="utf-8")
    assert table == POSITIONS.read_text(encoding="utf-8")
    profile = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    outcome = profile["outcome"]
    text = outcome["texts"][0]
    assert (text["cipher_words"], text["holes"]) == (len(rows), len(rows) - counts["exact"])
    assert text["read_share"] == outcome["fraction_read"] == counts["exact"] / len(rows)
    print("196 positions: 123 cold-exact, 39 new holes, 34 prior holes.")
    print("Coordinator alignment agrees at every position, and Spanish layout is preserved.")
    subprocess.run([sys.executable, "-IB", str(EVIDENCE / "replay_context.py")], check=True)


if __name__ == "__main__":
    main()
