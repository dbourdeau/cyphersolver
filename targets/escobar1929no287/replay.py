"""Mechanical replay for escobar1929no287 (War Ministry 27-letter reversed Beaufort, keyword LUCI)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
KEYWORD = "LUCI"
SHIFTS = [ALPHA.index(ch) for ch in KEYWORD]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {'R01': 'se volvieran tropas que', 'R02': 'espectaculo', 'R03': 'bochornoso en naco', 'R04': 'al seno', 'R05': 'nuestra causa'}


def mechanical():
    per = len(SHIFTS)
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if "\t" in ln:
            lbl, body = ln.split("\t", 1)
            if lbl.startswith("R"):
                nums = re.findall(r"\d+", body)
                pairs = []
                for i, tok in enumerate(nums):
                    p = ALPHA[(SHIFTS[i % per] - (int(tok) - 1)) % 27].lower()
                    pairs.append((f"{KEYWORD[i % per]}/{tok}", p))
                yield lbl, [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot = sum(len(pairs) for _, words in mechanical() for pairs in words)
    print(f"Replayed {n_tot} tokens under keyword {KEYWORD}.")
