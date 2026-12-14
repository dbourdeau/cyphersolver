"""Replay both arcs as a single undivided message. Run directly to check the files."""
import json
import re
from pathlib import Path
from string import ascii_uppercase

HERE = Path(__file__).resolve().parent
SOURCES = {"transcription": "transcription.txt", "key": "key.json", "reading": "reading.md"}
DIVIDED = False
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


key = json.loads(read(SOURCES["key"]))
arcs = [part.split() for part in re.findall(r"\{([\d ]+)\}", read(SOURCES["transcription"]))]


def mechanical():
    return [("Rathaus + Schule", [[(n, key["observed"][n]) for n in arc] for arc in arcs])]


def reading():
    text, = re.findall(r"⟦([^⟧]+)⟧", read(SOURCES["reading"]))
    return {"Rathaus + Schule": text}


if __name__ == "__main__":
    pairs = mechanical()[0][1]
    literal = iter("".join(v for _, v in arc) for arc in pairs)
    assert re.sub(r"\{[\d ]+\}", lambda _: "{" + next(literal) + "}",
                  read("transcription.txt")) == read("decryption.txt")
    assert [line for line in read("validation.tsv").splitlines() if not line.startswith("#")] == [
        f"{n}\t{v}" for arc in pairs for n, v in arc]
    # Compare all consonant omissions with the same vowel order, including unobserved slots.
    consonants = "".join(c for c in ascii_uppercase if c not in "AEIOU")
    tables = {c: "AEIOU" + consonants.replace(c, "") for c in consonants}
    assert tables["J"] == key["example_alphabet"]
    matches = [c for c, table in tables.items()
               if all(table[int(n) - key["first_number"]] == v for arc in pairs for n, v in arc)]
    assert matches == list("JKLM")
    words = next(iter(reading().values())).split()
    assert (len(words), sum("[" in w for w in words)) == (5, 1)
    print("All 23 numbers agree. Equivalent omissions:", *matches)
