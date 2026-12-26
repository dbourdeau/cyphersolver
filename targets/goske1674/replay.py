"""Governor Isbrand Goske (Cape of Good Hope) to Heren XVII, 2 June 1674 (Nationaal Archief 1.04.02 inv. 4010, scans 1046-1047).
24-letter sliding-alphabet tabula recta with three consecutive homophones per letter (1-72), keyed word-by-word by capital prefix.
Run: python replay.py [--write]
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
ALIAS = {"U": "V", "J": "I", "IJ": "Y", "[?L/Z]": "L"}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def alphabet():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    return "".join(r["letter"].strip() for r in rows)


def decode_token(alpha, prefix, num):
    if not (1 <= num <= 72):
        return None
    shift = alpha.index(ALIAS.get(prefix, prefix))
    return alpha[((num - 1) // 3 + shift) % 24]


def groups():
    out = []
    for line in read("transcription.txt").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split(None, 2)
        lab, prefix, rest = parts[0], parts[1], parts[2]
        doc = lab.split(".")[0]
        nums = [int(x) for x in re.findall(r"\d+", rest)]
        out.append((doc, lab, prefix, nums))
    return out


LABELS = list(dict.fromkeys(doc for doc, _, _, _ in groups()))


def mechanical():
    alpha = alphabet()
    res = {lab: [] for lab in LABELS}
    for doc, _, prefix, nums in groups():
        word = [(f"{prefix}:{n}", decode_token(alpha, prefix, n)) for n in nums]
        res[doc].append(word)
    return [(lab, res[lab]) for lab in LABELS]


def reading():
    text = read("reading.md")
    out = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\S+)", line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            for span in re.findall(r"⟦([^⟧]+)⟧", line):
                out[cur].append(" ".join(span.split()))
    return {k: " ".join(v) for k, v in out.items() if k in LABELS}


if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join("?" if v is None else v for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_replay.txt").write_text(
            "# mechanical output of key.tsv on transcription.txt\n" + "\n".join(rows) + "\n",
            encoding="utf-8",
        )
