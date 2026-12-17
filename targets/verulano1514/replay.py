"""Replay adapter (docs/_replay.py): the contributor's key (key.tsv, recovered from the ciphertext) on the two letters
ASMi cart. 1598 nos. 26 and 79 (DECODE R5500, R5553), compared with his reading (reading.md).

Run on its own (python replay.py) it prints the mechanical decryption, letter by letter."""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # the cipher runs on; words are counted over the reading
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "r5500_signs.txt, r5553_signs.txt", "reading": "reading.md"}
FILES = {"R5500": "r5500_signs.txt", "R5553": "r5553_signs.txt"}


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
                    words.append([(None, t[1:-1])]); continue
                if t[0] == "[":
                    continue                       # hole, blot or deletion on the leaf
                sign = t.strip("<>").rstrip("?!")
                v = "" if t.endswith("!") else key[sign]
                if v == "-":
                    v = ""
                elif v.startswith("["):
                    v = None                       # code sign without a sure value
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
        body = re.sub(r"\[(V\. Ex\.|papa|dolus|mq|Lxo|P\.)\]", " # ", body)   # code tags: no key value
        body = re.sub(r"\[n<u\]", "[n]", body)
        # a supplement that runs into lost text ("[ta …]", "[… consul]") sits in the loss: one hole
        body = re.sub(r"\[[^\]]*…[^\]]*\]", " # ", body)
        # a supplement over several words ("[o la Signo]") fills a hole or the torn edge: a hole
        body = re.sub(r"\[[^\]]*\s[^\]]*\]", " # ", body)
        out[label] = body
    return out


if __name__ == "__main__":
    for label, words in mechanical():
        print(label + ": " + " ".join("".join("?" if v is None else v for _, v in w) if w[0][0] is not None else "<" + w[0][1] + ">" for w in words))
