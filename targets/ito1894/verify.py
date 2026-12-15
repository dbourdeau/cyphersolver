"""Reproduce the manuscript-column readings and editorial segment counts."""
import csv
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

def rows(path):
    with (HERE / path).open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))

def check():
    key = {row["cipher"]: row["plain"] for row in rows("key.tsv")}
    assert len(key) == 45 and all(key[v] == k for k, v in key.items())
    assert [k for k, v in key.items() if k == v] == ["ヲ"]
    for doc in ("4651", "4637"):
        cipher = rows(f"{doc}/transcription.tsv")
        deciphered = rows(f"{doc}/decryption.tsv")
        literal = []
        for source, edition in zip(cipher, deciphered, strict=True):
            assert all(source[k] == edition[k] for k in source)
            text = unicodedata.normalize("NFD", source["cipher"])
            decoded = "".join(ch if unicodedata.combining(ch) else key[ch] for ch in text)
            line = unicodedata.normalize("NFC", decoded)
            assert line == edition["literal_kana"], source["column"]
            literal.append(line)
        segments = rows(f"{doc}/segments.tsv")
        joined = "".join(literal)
        assert joined == "".join(s["literal_kana"] for s in segments)
        unqualified = sum(s["review"] == "admit" for s in segments)
        print(f"{doc}: {len(cipher)} columns, {len(joined)} kana, "
              f"{unqualified}/{len(segments)} unqualified editorial segments")

if __name__ == "__main__":
    check()
