"""Mechanical replay for vilchis1932 (War Ministry 27-letter reversed Beaufort, keyword SOL)."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
KEYWORD = "SOL"
SHIFTS = [ALPHA.index(ch) for ch in KEYWORD]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {'R01': 'ja[p]oneses pretestando', 'R02': 'pesca exploraron', 'R03': 'cientificamente tomando', 'R04': 'fo[t]ografi[as plano]', 'R05': 'costas [h]asta', 'R06': 'ensenada [y sur california kobayashi]', 'R07': 'comisionado jap[o]n', 'R08': 'vive esa', 'R09': 'excursion o marzo', 'R10': 'pasado golfo', 'R11': 'california q[u]edo', 'R12': 'tierra san', 'R13': 'felipe ca[l]', 'R14': 's[i]endo mexicali', 'R15': 'concesionario amaguchi', 'R16': 'encuentrase f[o]ndeado', 'R17': 'kumano cinco', 'R18': 'san luis', 'R19': 'kumano tres', 'R20': 'y dos', 'R21': 'ca[t]orce tripulantes', 'R22': 'b[ah]ia tortugas', 'R23': 'kumano u[n]o', 'R24': 'seis tri[p]ulantes', 'R25': 'fondeado ensenada', 'R26': 'kumano seis', 'R27': 'y siete fondeados', 'R28': 'manz[an]illo salgo'}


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
                    v = int(tok); p = ALPHA[(SHIFTS[i % per] - (v - 1)) % 27].lower() if 1 <= v <= 27 else None
                    pairs.append((f"{KEYWORD[i % per]}/{tok}", p))
                yield lbl, [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot = sum(len(pairs) for _, words in mechanical() for pairs in words)
    print(f"Replayed {n_tot} tokens under keyword {KEYWORD}.")
