"""Mechanical replay for quiroga1932 (War Ministry 27-letter reversed Beaufort, keyword IZO)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
KEYWORD = "IZO"
SHIFTS = [ALPHA.index(ch) for ch in KEYWORD]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {'R01': '[se] formara', 'R02': 'consejo guerra', 'R03': 's[u]marisimo', 'R04': 'prisioneros', 'R05': 'a rebeldes', 'R06': 'consejo co[nd]eno', 'R07': 'a sufrir', 'R08': 'la pena', 'R09': 'de mu[e]rte', 'R10': 'jefes de', 'R11': 'gav[i]lla', 'R12': 'eleuterio alvarez', 'R13': 'romual[d]o delin', 'R14': 'y luis', 'R15': 'gonzalez', 'R16': 'paco merino', 'R17': 'y jose', 'R18': 'm[a]ria peralta', 'R19': 'rafael tontle', 'R20': 'y antonio', 'R21': 'tecam', 'R22': 'rufino gonzalez', 'R23': 'federico ortiz', 'R24': 'fueron ejec[u]tados', 'R25': 'en los', 'R26': 'lugares', 'R27': '[en]', 'R28': 'que se', 'R29': 'levantaron en', 'R30': 'a[r]mas resto prisioneros', 'R31': 'fueron consignados'}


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
