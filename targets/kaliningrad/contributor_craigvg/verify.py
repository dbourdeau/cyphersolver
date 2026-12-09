"""Rebuild the square permutation and score two public sources. No lab code imports."""

import csv
import re
import sys
from pathlib import Path
from dataclasses import dataclass
from hashlib import sha256
from html import unescape
from itertools import accumulate
from urllib.request import Request, urlopen

COMMIT = "0c5ee346371b9e7e318ec6a044370d2c76ed8b4e"
TRANSCRIPT = f"https://raw.githubusercontent.com/antalez/baltiysk-bottle-note/{COMMIT}/transcript/transcript_v3.4.txt"
LYRICS = "https://lieder-aus-der-ddr.de/einheitslied/"
N = 13
AREA = N * N
GAPS = (
    {100, 111, 155},
    set(),
    {*range(34, 39), 101, 102},
    set(),
    set(),
    set(range(26, 52)),
)
CUTOFFS = (166, 169, 162, 169, 169, 143)
# A letter and its attached marks travel together; v3.4 notation supplies f2 and the double tick.
TOKEN = re.compile(r"""([a-zA-Zöüê])2?([.'"]*)""")


def get(url):
    with urlopen(
        Request(url, headers={"User-Agent": "Baltiysk-edition/1.0"}), timeout=25
    ) as response:
        return response.read()


def sources():
    transcript = (Path(__file__).resolve().parent.parent / "contributor_antalez/transcript_v3.4.txt").read_bytes()
    if (
        sha256(transcript).hexdigest()
        != "d73fe4926d23a002fa30ddc58aea095cbadb931877a964fe3630b1062ab1b2d2"
    ):
        raise ValueError("Pinned transcription SHA-256 mismatch")
    page = get(LYRICS).decode()
    blocks = re.findall(r'<div class="et_pb_text_inner">([^<>]+)</div>', page)
    verses = [
        unescape(b)
        for b in blocks
        if b.startswith(("Freundschaft!", "Einheit!", "Frieden!"))
    ]
    digest = sha256("\n".join(verses).encode()).hexdigest()
    if (
        len(verses) != 3
        or digest != "a2d6357e0f83d98e2e85dde4ad95877c4d8e48892d4f7b6dd0fcb322e78d2373"
    ):
        raise ValueError("Published verses differ from the verified source")
    copy = transcript.decode().splitlines()
    assert copy.pop() == "eimat"
    return copy, verses


def route(axis=0, bottom=False, right=False, snake=True):
    order = []
    for u in range(N):
        for v in range(N):
            a = N - 1 - u if bottom else u
            b = N - 1 - v if right ^ (snake and u % 2 == 1) else v
            order.append(b * N + a if axis else a * N + b)
    return order


def key(path=None, period=12, first=2, increment=1, slip=None):
    """Cipher cell for each successive plain letter. Pass and jump ordinal both start at one."""
    available = route() if path is None else list(path)
    order = []
    lap = 0
    while available:
        lap += 1
        places = []
        at = 0
        while at < len(available):
            places.append(at)
            jump = len(places)
            stride = 1 + (first - 1 + increment * (jump - 1)) % period
            if slip and (lap, jump) == slip[:2]:
                stride += slip[2]
            if stride < 1:
                return None
            at += stride
        order.extend(available[i] for i in places)
        selected = set(places)
        available = [c for i, c in enumerate(available) if i not in selected]
    assert sorted(order) == list(range(AREA))
    return order


def encipher(plain, order):
    output = [None] * AREA
    for char, cell in zip(plain, order, strict=True):
        output[cell] = char
    return output


def decipher(cipher, order):
    return [cipher[c] for c in order]


@dataclass(frozen=True)
class Cell:
    notation: str
    char: str
    apostrophe: bool
    double_tick: bool
    hat: bool
    dotted: bool


def parse_copy(copy):
    result = []
    for match in re.finditer(r"\S+", copy):
        word = match.group()
        multi = word.count(".") > 1
        for token in TOKEN.finditer(word):
            char, marks = token.groups()
            result.append(
                Cell(
                    token.group(),
                    char.lower().replace("ê", "e"),
                    "'" in marks,
                    '"' in marks,
                    char == "ê",
                    multi and "." in marks,
                )
            )
    assert len(result) == sum(CUTOFFS)
    bounds = [0, *accumulate(CUTOFFS)]
    grids = []
    for start, end, missing in zip(bounds, bounds[1:], GAPS):
        present = iter(result[start:end])
        grids.append([None if i in missing else next(present) for i in range(AREA)])
        assert next(present, None) is None
    return grids


def plain(verses, variant, gap_pad=True, omit=None):
    words = re.findall(r"[^\W\d_]+", "Einheitslied " + " ".join(verses).lower())
    words[0] = words[0].lower()
    if variant:
        text = " ".join(words)
        # All substitutions apply to whole phrases in the published verses.
        for before, after in (
            ("unsrer kinder", "unserer kinder"),
            ("unserm volke", "useem volke"),
            ("dämmt", "dammt"),
            (
                "wir rufen einheit einheit werden",
                "wir rufen einheit einheit einheit werden",
            ),
            ("frieden wollen alle guten", "frieden wollen guten"),
            (
                "wir rufen frieden frieden werden",
                "wir rufen frieden frieden frieden werden",
            ),
        ):
            assert before in text
            if before != omit:
                text = text.replace(before, after)
        words = text.split()
    letters = "".join(words)
    ends = {n - 1 for n in accumulate(map(len, words))}
    if variant and gap_pad:
        # In the damaged S6 word, downstream text needs one more position.
        # This unspecified sign falls in a physically absent row; do not guess it.
        at = 5 * AREA + 124
        letters = letters[:at] + "?" + letters[at:]
        ends = {n + (n >= at) for n in ends}
    return letters, ends


def main():
    if not __debug__:
        sys.exit("Run without -O to enable verification.")
    lines, verses = sources()
    grids = parse_copy(" ".join(lines))
    locations = iter((line, n) for line, text in enumerate(lines, 1)
                     for n, _ in enumerate(TOKEN.finditer(text), 1))
    regular = key()
    corrected = key(slip=(11, 3, 1))
    refs = [plain(verses, variant)[0] for variant in (False, True)]
    inverse = {cell: i for i, cell in enumerate(corrected)}
    for edit in ("unsrer kinder", "unserm volke", "dämmt", "wir rufen einheit einheit werden",
                 "frieden wollen alle guten", "wir rufen frieden frieden werden"):
        reference = plain(verses, True, omit=edit)[0]
        hits = sum(cell.char == reference[s*AREA+i] for s, grid in enumerate(grids)
                   for i, c in enumerate(corrected) if (cell := grid[c]) is not None)
        print(f"Without edit {edit!r}: {hits}/978", file=sys.stderr)
    unpadded = plain(verses, True, gap_pad=False)[0]
    hits = sum(cell.char == unpadded[5*AREA+i] for i, c in enumerate(corrected)
               if (cell := grids[5][c]) is not None)
    print(f"S6 without unknown position: {hits}/143", file=sys.stderr)
    columns = []
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("square", "row", "column", "v3.4_line", "letter_in_line",
                     "index_in_square", "index_in_song", "published", "reconstructed"))
    for square, grid in enumerate(grids):
        offset = square * AREA
        counts = []
        for ref in refs:
            for order in (regular, corrected):
                counts.append(sum(grid[c] is not None and grid[c].char == ref[offset+i]
                                  for i, c in enumerate(order)))
        columns.append(counts)
        for c, cell in enumerate(grid):
            i = inverse[c]
            flags = ["missing" if cell is None else
                     "match" if cell.char == ref[offset+i] else "mismatch" for ref in refs]
            line, letter = next(locations) if cell else ("-", "-")
            writer.writerow((square+1, c//N+1, c%N+1, line, letter, i+1, offset+i+1, *flags))
    assert next(locations, None) is None
    expected = [(155,104,43,66,18,5), (161,104,49,66,17,5),
                (155,164,152,157,158,119), (161,168,158,163,164,124)]
    assert list(zip(*columns)) == expected
    for name, counts in zip(("published regular", "published corrected",
                             "reconstructed regular", "reconstructed corrected"), expected):
        print(name, *counts, f"{sum(counts)}/978", file=sys.stderr)


if __name__ == "__main__":
    main()
