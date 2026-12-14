"""Check both cipher passages and the separate December key witness."""
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv", transcription="transcription.txt", reading="reading.md")


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def letters(s):
    return re.sub("[^a-z]", "", unicodedata.normalize("NFD", s.lower()))


KEY = {r["code"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}
BLOCKS = re.findall(r"(?m)(?:^\d\d(?: \d\d)*\n)+", read("transcription.txt"))


def mechanical():
    return [(str(i), [[(x, KEY[x]) for x in run.split()]]) for i, run in enumerate(BLOCKS, 1)]


def reading():
    return {str(i): s for i, s in enumerate(re.findall("⟦([^⟧]+)⟧", read("reading.md")), 1)}


def witness():
    rows = list(csv.reader(read("witness.tsv").splitlines(), delimiter="\t"))[1:]
    counts = Counter()
    for i, (groups, text) in enumerate(rows):
        figures = groups.split()
        raw = "".join(KEY[x] for x in figures)
        expected = letters(text)
        if i == 0:
            assert raw[20:31] == "complicidad" and expected[20:32] == "complicacion"
            assert (figures[31], figures[62]) == ("86", "91") and raw[31] + raw[62] == "di"
            raw, expected = raw[:20] + raw[31:], expected[:20] + expected[32:]
            del figures[20:31]
        assert raw == expected
        counts.update(1 + (int(g) - 1) // 26 for g in figures)
    assert counts == {1: 76, 2: 36, 3: 6, 4: 2}
    print("6707 outside the variant:", sum(counts.values()), "agreements by band", dict(counts))


def audit():
    assert len(KEY) == 100
    for j in range(100):
        assert KEY[f"{(j+1)%100:02}"] == chr(97 + (ord("yuqw"[j//26]) - 97 + j) % 26)
    assert [len(r.split()) for r in BLOCKS] == [34, 35]
    lines = ["run\tfigures\tliteral"]
    pairs = ["# model: es-modern", "# source: both runs of no. 2425, separated at y mañana"]
    firm = total = 0
    for label, (pairs_run,) in mechanical():
        if label == "2":
            pairs.append("break\t?")
        pairs.extend(f"{s}\t{v}" for s, v in pairs_run)
        for line in BLOCKS[int(label)-1].splitlines():
            lines.append(f"{label}\t{line}\t{''.join(KEY[x] for x in line.split())}")
        span = reading()[label]
        assert letters(span) == "".join(v for s, v in pairs_run)
        words = span.split()
        firm += sum("[" not in w for w in words)
        total += len(words)
    assert (firm, total) == (6, 11)
    print("No. 2425:", firm, "firm of", total)
    for name, entries in [("decryption.tsv", lines), ("validation.tsv", pairs)]:
        s = "\n".join(entries) + "\n"
        if "--write" in sys.argv:
            (HERE / name).write_text(s, encoding="utf-8")
        assert read(name) == s
    if (HERE / "profile.json").exists():
        out = json.loads(read("profile.json"))["outcome"]
        t, = out["texts"]
        assert t["cipher_words"] == total and t["holes"] == total - firm
        assert out["fraction_read"] == t["read_share"] == firm / total
    witness()


if __name__ == "__main__":
    audit()
