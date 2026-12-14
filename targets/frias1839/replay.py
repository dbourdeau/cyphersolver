"""Replay the 10 July cipher and the 2 July comparison with the printed key."""
import csv
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.txt",
}
CONTEXT = "He dejado de estar"


def table(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def text(filename):
    return (HERE / filename).read_text(encoding="utf-8")


KEY = {row["sign"]: row["machine_value"] for row in table(SOURCES["key"])}
POLYPHONY = {
    row["sign"]: [row["other_print_value"]]
    for row in table(SOURCES["key"])
    if row["other_print_value"]
}


def rows():
    return [line.strip() for line in text(SOURCES["transcription"]).splitlines()
            if line.strip() and not line.startswith("#")]


def groups(line):
    return [word.split() for word in line.split("/")]


def decipher(line):
    return " ".join("".join(KEY[sign] for sign in word) for word in groups(line))


def mechanical():
    anchor = [[(None, word)] for word in CONTEXT.split()]
    cipher = [[(sign, KEY[sign]) for sign in group] for line in rows() for group in groups(line)]
    return [("11979", anchor + cipher)]


def reading():
    return {"11979": text(SOURCES["reading"]).strip()}


def main():
    lines = rows()
    cold = [sign for line in lines for group in groups(line) for sign in group]
    passes = {row["pass"]: row["glyphs"].split() for row in table("first-passes.tsv")}
    assert cold == passes["cold"] and len(cold) == 35
    differences = [(i, earlier, later) for i, (earlier, later)
                   in enumerate(zip(passes["initial"], cold, strict=True), 1) if earlier != later]
    assert differences == [(3, "v", "y")]

    literal = "\n".join(decipher(line) for line in lines) + "\n"
    assert literal == text("decryption.txt")
    value = dict(zip("⊥δΠʚφΛ", ("b", "d", "k", "r", "f", "l"), strict=True))
    comparison, = table("comparison/11977.tsv")
    initial = [value[shape] for shape in comparison["initial_shapes"].split()]
    assert initial == comparison["cold_shapes"].split()
    witness = "".join(KEY[sign] for sign in initial)
    assert witness == "mierda"

    sentence = reading()["11979"]
    anchor = f"⟨{CONTEXT}⟩ "
    assert sentence.startswith(anchor)
    words = re.findall(r"\[\?[^\]]+\]|[A-Za-z]+", sentence[len(anchor):])
    assert len(words) == sum(len(groups(line)) for line in lines) == 10
    holes = sum(word.startswith("[?") for word in words)
    assert holes == 2

    print(f"11.979: {len(cold) - len(differences)}/{len(cold)} initial/cold sign labels agree")
    print("Position 3: initial V/c, cold fork/n; graphic dispute retained")
    print(f"11.979: {len(words) - holes}/{len(words)} strict cipher words, {holes} open")
    print("11.979 mechanical (b and s as display defaults):")
    print(literal, end="")
    print(f"11.977, line 4 positions 18–23: {witness}, compared with print {comparison['edition']}")


if __name__ == "__main__":
    main()
