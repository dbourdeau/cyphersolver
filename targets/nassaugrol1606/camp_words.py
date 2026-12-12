"""Usage: python3 camp_words.py /path/to/archivesoucorres02groe_djvu.txt"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys
import unicodedata


def compare(label, text):
    plain = unicodedata.normalize("NFD", text.lower())
    words = re.findall("[a-z]+", "".join(c for c in plain if not unicodedata.combining(c)))
    loc, whole, date, arrival, adjacent, gap = [Counter() for _ in range(6)]
    for i, word in enumerate(words):
        if word == "im":
            loc.update(words[i+1:i+2])
            if i and words[i-1] == "datum":
                date.update(words[i+1:i+2])
        if word == "gantzen":
            whole.update(words[i+1:i+2])
            if "angelangt" in words[i+2:i+6]:
                arrival.update(words[i+1:i+2])
        if word in {"aufzubrechen", "auffzubrechen", "ufzubrechen", "uffzubrechen"}:
            if i:
                adjacent[words[i-1]] += 1
            if i >= 2:
                gap[words[i-2]] += 1
    common = loc.keys() & whole.keys()
    print(label, len(words), "tokens,", len(loc), len(whole), len(common), "distinct im, gantzen, both")
    if len(common) <= 10:
        print("both", sorted(common))
    for name, counts in [("adjacent", adjacent), ("one intervening", gap)]:
        print(name, sum(counts.values()), "intersection", sorted(common & counts.keys()))
    print("lager counts (im, gantzen, adjacent, gap)", *(d["lager"] for d in (loc, whole, adjacent, gap)))
    for name, counts in [("datum im", date), ("gantzen X ... angelangt", arrival)]:
        print(name, "lager", counts["lager"], "of", sum(counts.values()))


if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    if sha256(raw).hexdigest() != "c16cc383181624c39b95bb863a03edffe273e72b1cc38bd75fa722c29b583580":
        raise SystemExit("OCR checksum differs from the edition tested")
    compare("Nassau II", raw.decode())
    root = Path(__file__).resolve().parents[2] / "lang" / "corpora"
    for era in ("1470-1610", "1630-1670"):
        compare(era, (root / f"de-dta-{era}.txt").read_text(encoding="utf-8"))
