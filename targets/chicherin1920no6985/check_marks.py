"""Check the marks in reading_ru.md against words.tsv. Run: python3 -I check_marks.py

A word that words.tsv calls read must stand in the reading without a mark and give the key output letter by letter.
A word that it calls a hole must carry square brackets, and every letter outside the brackets must stand in the key output.
The translation must have the same number of marked words. The transliteration is the one of measure_print.py.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LATIN = dict(zip("абвгдежзийклмнопрстуфхцыьэ", "ABVGDEJZIIKLMNOPRSTUFHCYQE"),
             ч="CH", ш="SH", щ="SC", ю="IU", я="IA")


def body(name):
    text = (HERE / name).read_text(encoding="utf-8")
    return " ".join(line[1:] for line in text.splitlines() if line.startswith(">"))


def pattern(word):
    out, inside = "", False
    for letter in word.lower():
        if letter in "[]":
            inside = letter == "["
        else:
            out += ".{0,2}" if inside else LATIN[letter]
    return out


def main():
    with (HERE / "words.tsv").open(encoding="utf-8", newline="") as source:
        rows = [row for row in csv.DictReader(source, delimiter="\t") if row["status"] != "mark"]
    russian = body("reading_ru.md")
    words = re.findall(r"[А-Яа-я\[\]]+", russian)
    assert len(words) == len(rows)
    for word, row in zip(words, rows):
        marked = "[" in word
        assert marked == (row["status"] == "hole"), (word, row)
        assert re.fullmatch(pattern(word), row["letters"]), (word, row)
        if marked:
            assert re.sub(r"[\[\]]", "", word).lower() == row["word"].lower().replace("ё", "е"), (word, row)
    holes = sum("[" in word for word in words)
    printed = len(re.findall(r"\{[^}]*\[[^}]*\}", russian))
    english = body("translation_en.md")
    assert english.count("[") == holes and len(re.findall(r"\{\[[^}]*\]\}", english)) == printed
    print(f"{len(words)} words, {holes} marked holes, {printed} of them spelled from the 1959 print. "
          "Every unmarked word is exact in the key output. The translation has the same marks.")


if __name__ == "__main__":
    main()
