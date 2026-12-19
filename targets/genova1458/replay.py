"""Replay adapter (docs/_replay.py): the contributor's key (key.tsv, recovered from the ciphertext) on the five letters
of family L, ASMi cart. 1598 nos. 90, 91, 108 (upper slip), 109, 110 (DECODE R5564, R5565, R5582, R5583, R5584),
compared with his reading (reading.md).

The open rectangle sign SQ is read *Re de Aragona* by the contributor as a hypothesis; it is a probable code value
here, so the replay gives it no key value and the reading's `{Re de Aragona}` is a hole. The unexplained signs
written in the sign lists as `[3e]`, `[po]`, `[zc]`, `[star2]` are holes on both sides.

Run on its own (python replay.py) it prints the mechanical decryption, letter by letter."""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # the cipher runs on; words are counted over the reading
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "r5564_signs.txt, r5565_signs.txt, r5582_signs.txt, r5583_signs.txt, r5584_signs.txt",
           "reading": "reading.md"}
FILES = {"R5564": "r5564_signs.txt", "R5565": "r5565_signs.txt", "R5582": "r5582_signs.txt",
         "R5583": "r5583_signs.txt", "R5584": "r5584_signs.txt"}
PROBABLE = {"SQ"}


def key_table():
    with open(HERE / "key.tsv", encoding="utf-8") as f:
        return {r["sign"]: r["value"] for r in csv.DictReader(f, delimiter="\t", quoting=3)}


def mechanical():
    key = key_table()
    out = []
    for label, fn in FILES.items():
        words = []
        for s in (HERE / fn).read_text(encoding="utf-8").splitlines():
            if not s or s[0] == "#":
                continue
            units = []
            for t in re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", s.split(" ", 1)[1]):
                if t[0] == "{":
                    if units:
                        words.append(units); units = []
                    words.append([(None, t[1:-1])]); continue
                if t[0] == "[":
                    continue                       # unexplained sign
                sign = t.rstrip("?!")
                v = "" if t.endswith("!") else key[sign]
                if v == "-":
                    v = ""
                if sign in PROBABLE:
                    v = None                       # probable code value only
                units.append((sign, v))
            if units:
                words.append(units)
        out.append((label, words))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    out = {}
    for label in FILES:
        m = re.search(rf"^## {label}\s*$(.*?)(?=^\*\*English|^## )", text, re.M | re.S)
        body = " ".join(l.lstrip("> ").strip() for l in m.group(1).splitlines() if l.startswith(">"))
        body = body.replace("**", "")
        body = body.replace("{Re de Aragona}", " # ")              # probable code value: no key value
        body = re.sub(r"\[(\w+)<\w+\]", r"[\1]", body)             # [t<b]: t read where the key gives b
        out[label] = body
    return out


if __name__ == "__main__":
    for label, words in mechanical():
        print(label + ": " + " ".join("".join("?" if v is None else v for _, v in w) if w[0][0] is not None else "<" + w[0][1] + ">" for w in words))
