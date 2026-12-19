"""Replay adapter (docs/_replay.py): Pietro Cotta's key (Cremona ms. Albertoni 97 f. 48r, as settled in cotta1453) on four Cotta
letters of ASMi cart. 1597 (DECODE R5437, R5443, R5444, R5467). Run on its own it prints the mechanical decryption."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
DOCS = ("r5437", "r5443", "r5444", "r5467")
SOURCES = {"key": "key_albertoni97_f48r.tsv",
           "transcription": [f"transcription_{d}.txt" for d in DOCS],
           "reading": [f"reading_{d}.md" for d in DOCS]}


def key_table():
    table = {}
    for row in (HERE / SOURCES["key"]).read_text(encoding="utf-8").splitlines()[1:]:
        f = row.split("\t")
        table.setdefault(f[1], f[2])
    return table


def mechanical():
    key = key_table()
    out = []
    for d in DOCS:
        for row in (HERE / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(L\w+):(.*)$", row)
            if not m:
                continue
            words = []
            for part in re.split(r"(<clear>.*?</clear>)", m.group(2)):
                if part.startswith("<clear>"):
                    words.append([(None, part[7:-8])])
                    continue
                for group in re.split(r"(?:^|\s)/(?=\s|$)", part):
                    units = []
                    for tok in group.split():
                        v = key.get(tok)
                        if v == "NULL":
                            v = ""
                        elif v is not None and v.startswith("NAME:"):
                            v = v[5:].replace(" ", "")
                        units.append((tok, v))
                    if units:
                        words.append(units)
            out.append((f"{d}.{m.group(1)}", words))
    return out


def reading():
    out = {}
    for d in DOCS:
        for row in (HERE / f"reading_{d}.md").read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(L\w+):\s*(.*)$", row)
            if m:
                out[f"{d}.{m.group(1)}"] = m.group(2)
    return out


if __name__ == "__main__":
    for label, words in mechanical():
        print(label + ": " + " ".join("".join("?" if v is None else v for _, v in w) if w[0][0] is not None else "<" + w[0][1] + ">" for w in words))
