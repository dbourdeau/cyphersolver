"""Apply the published key by physical line, then compare the written word groups."""
import csv
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent

def rows(name):
    with (HERE / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def base_letters(word):
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if c.isalpha())

def decode(text, key):
    # Match marked signs before unmarked ones; keep punctuation and line-end hyphens.
    return "".join(key[s] if s[0].isalnum() else s for s in re.findall(r"r~|4_|.", text))

def check():
    key = {r["sign"]: r["letters"] for r in rows("key.tsv")}
    lines = rows("transcription.tsv")
    blocks = {}
    for source, r in zip(lines, rows("decryption.tsv"), strict=True):
        assert source["line"] == r["line"] and source["cipher"] == r["cipher"]
        assert decode(source["cipher"], key) == r["literal"], r["line"]
        blocks.setdefault(r["line"][:2], []).append(r["literal"])
    words = [(f"{block}W{i:02}", word)
             for block, lines in blocks.items()
             for i, word in enumerate(re.sub(r"-\n", "", "\n".join(lines)).split(), 1)]
    failures = []
    readings = rows("words.tsv")
    edition = (HERE / "reading.md").read_text(encoding="utf-8")
    assert base_letters(edition) == "".join(base_letters(r["reading"]) for r in readings)
    for (loc, literal), reading in zip(words, readings, strict=True):
        assert loc == reading["location"]
        if base_letters(literal) != base_letters(reading["reading"]):
            failures.append((loc, base_letters(literal), reading["reading"]))
    assert failures == [("B2W09", "masim", "naším")] and len(words) == 79
    print(f"{len(words)-len(failures)}/{len(words)} written groups match. B2W09 gives masim, edited to naším.")

if __name__ == "__main__":
    check()
