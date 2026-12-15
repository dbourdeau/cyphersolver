"""Replay adapter (docs/_replay.py): Alessandro Sforza's key of 1 Aug 1452, Cremona ms. Albertoni 97 (PDF p. 55 right), on the letter ASMi cart. 1597 no. 140 (DECODE R5447).

Run on its own (python3 replay.py) it prints the mechanical decryption, line by line, which is decryption_r5447.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # the scribe's gaps do not mark words reliably; words are counted over the reading
POLYPHONY = {}
SOURCES = {"key": "key_albertoni97_alessandro1452.tsv", "transcription": "transcription_r5447.txt", "reading": "reading_r5447.md"}


def key_table():
    table = {}
    for row in (HERE / SOURCES["key"]).read_text(encoding="utf-8").splitlines()[1:]:
        f = row.split("\t")
        if f[1] not in ("-", ""):
            table.setdefault(f[1], f[2])      # first position holding a token wins
    return table


def mechanical():
    key = key_table()
    out = []
    for row in (HERE / SOURCES["transcription"]).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(L\d+):(.*)$", row)
        if not m:
            continue
        words = []
        body = re.sub(r"\{struck[^}]*start\}.*?\{struck[^}]*end\}", " ", m.group(2))   # spans struck through by the scribe
        for part in re.split(r"(<clear>.*?</clear>)", body):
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
        out.append((m.group(1), words))
    return out


def reading():
    out = {}
    for row in (HERE / SOURCES["reading"]).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(L\d+):\s*(.*)$", row)
        if m:
            out[m.group(1)] = m.group(2)
    return out


if __name__ == "__main__":
    for label, words in mechanical():
        print(label + ": " + " ".join("".join("?" if v is None else v for _, v in w) if w[0][0] is not None else "<" + w[0][1] + ">" for w in words))
