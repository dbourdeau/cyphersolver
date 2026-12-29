"""Mechanical replay for hernandez1910 (catalogue #13043, Clave 3)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

READINGS = {
    "P125_R01": "dieron tiempo a",
    "P125_R02": "revoltosos",
    "P125_R03": "nse potentes",
    "P125_R04": "estan bien armados",
    "P125_R05": "partidas que merodean por",
    "P125_R06": "esta en ciudad guerrero",
    "P125_R07": "distrito",
    "P125_R08": "ciudad",
    "P125_R09": "sitiada",
    "P125_R10": "rev[o]ltoso[s]",
    "P125_R11": "dia",
    "P125_R12": "se rindio",
    "P125_R13": "prisioneras",
    "P125_R14": "mande",
    "P125_R15": "columna de mil hombres",
    "P125_R16": "tres armas con",
    "P125_R17": "atacar esa plaza",
    "P125_R18": "tomarla",
    "P125_R19": "tambien tiene pu[nt]os ocupados por rev[o]ltoso[s]",
    "P192_R01": "dificultad",
    "P192_R02": "dar ordenes",
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rid, ct = ln.split("\t", 1)
        pairs = [(t, mp.get(t, None)) for t in ct.split()]
        yield rid.strip(), [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, runs in mechanical():
        for pairs in runs:
            for _, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} cipher numbers ({n_map} mapped, {n_tot - n_map} unmapped).")
