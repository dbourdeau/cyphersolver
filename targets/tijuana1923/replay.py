"""Replay the full reciprocal table and audit every word against its letter positions."""
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv", transcription="transcription.txt", reading="reading.md")


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def table(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t"))


KEY = {r["cipher"]: r["plain"] for r in table("key.tsv")}
FIT = {r["cipher"]: r["initial_fit"] for r in table("key.tsv") if len(r["initial_fit"]) == 1}
ROWS = [s for s in read("transcription.txt").splitlines() if s and not s.startswith("#")]
CIPHER = "".join(ROWS).replace(" ", "")


def mechanical():
    # Anchor the alignments at the documented word spans. A running edit
    # alignment otherwise borrows letters across the edges of damaged words.
    for r in table("words.tsv"):
        s = CIPHER[int(r["start"]) - 1:int(r["end"])]
        yield r["start"], [[(x, KEY[x]) for x in s]]


def spanish():
    return " ".join(re.findall("⟦([^⟧]+)⟧", read("reading.md"))).replace("[es a]", "[es] [a]").split()


def reading():
    words = spanish()
    spans = {}
    for r in table("words.tsv"):
        k = int(r["slots"])
        spans[r["start"]] = " ".join(words[:k])
        del words[:k]
    assert not words
    return spans


def audit():
    assert len(KEY) == 26 and len(FIT) == 23
    assert all(x.lower() == KEY[y.upper()] and x.lower() != y for x, y in KEY.items())
    assert set(FIT) == set(CIPHER[160:545])
    assert sum(FIT[x] == KEY[x] for x in FIT) == 21
    assert len(CIPHER) == 1413 and set(KEY) - set(CIPHER) == {"S"}
    marks = spanish()
    n = total = firm = fit = 0
    reserve = [0, 0, 0]
    for row in table("words.tsv"):
        end, slots = int(row["end"]), int(row["slots"])
        assert int(row["start"]) == n + 1 and n < end
        codes = CIPHER[n:end]
        assert row["literal"] == "".join(KEY[x] for x in codes)
        words = marks[total:total+slots]
        assert row["reading"] == " ".join(words)
        exact = sum("[" not in w for w in words)
        assert exact == int(row["firm"]) and (exact == 0 or slots == 1)
        if exact:
            assert re.sub("[^a-z]", "", unicodedata.normalize("NFD", words[0].lower())) == row["literal"]
        same = exact and row["literal"] == "".join(FIT.get(x, "?") for x in codes)
        if n >= 545:
            reserve = [reserve[0] + same, reserve[1] + exact, reserve[2] + slots]
        total += slots
        firm += exact
        fit += same
        n = end
    assert n == len(CIPHER) and total == len(marks)
    assert (fit, firm, total) == (175, 191, 250) and reserve == [117, 131, 162]
    print("Initial fit, completed table, estimated slots:", fit, firm, total, "pp. 37–38:", reserve)
    lines = ["page\tline\tcipher\tliteral"]
    for page, subset in [(36, ROWS[:10]), (37, ROWS[10:22]), (38, ROWS[22:])]:
        for i, row in enumerate(subset, 1):
            lines.append(f"{page}\t{i}\t{row}\t{''.join(KEY.get(x, ' ') for x in row)}")
    pairs = ["# model: es-modern", "# source: all letters of no. 12 in order, key.tsv plain column"]
    pairs.extend(f"{x}\t{KEY[x]}" for x in CIPHER)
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


if __name__ == "__main__":
    audit()
