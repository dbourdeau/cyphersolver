"""Mechanical replay for villasenor1917 (catalogue #12995)."""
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
    "P206_R01": "fuerzas",
    "P206_R02": "cubrian",
    "P206_R03": "diez veces",
    "P206_R04": "hoy estan",
    "P206_R05": "mis ordenes",
    "P206_R06": "puntos",
    "P206_R07": "puntos",
    "P206_R08": "cubren",
    "P206_R09": "fuerzas que",
    "P206_R10": "mis ordenes",
    "P206_R11": "puntos",
    "P206_R12": "comprendidos",
    "P206_R13": "cubren",
    "P206_R14": "ochocientos cincuenta",
    "P206_R15": "operan en las fronteras de"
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
