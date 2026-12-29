"""Mechanical replay for hernandez1916_alfa (catalogue #13010)."""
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
    "P048_R01": "gente",
    "P048_R02": "haberes pagador",
    "P048_R03": "dificultades",
    "P048_R04": "fondos efectivo",
    "P048_R05": "ferrocarril mexicano",
    "P048_R06": "carro",
    "P048_R07": "caja y que",
    "P048_R08": "luego",
    "P048_R09": "puebla",
    "P048_R10": "express cobra excesivo flete por sacos dinero",
    "P048_R11": "pagador",
    "P048_R12": "se presente y",
    "P048_R13": "que forma puedo"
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
