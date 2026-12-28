"""Mechanical replay for gonzalez1917_mariel (catalogue #12998)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {"91": ["cion", "sion"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphertext.txt",
    "reading": "reading.md",
}

READINGS = {
    "P037_R01": "orden de aprehen[s]ion en contra",
    "P037_R02": "a colocar sus fuerza[s] en condiciones",
    "P037_R03": "posibles ventajosas prudente",
    "P037_R04": "habilmente de tal modo",
    "P037_R05": "aprehender a los",
    "P037_R06": "oficiales anuentes",
    "P037_R07": "telegrafistas copias de",
    "P037_R08": "general lechuga",
    "P037_R09": "tte corl carballo",
    "P037_R10": "las cartas de carballo y los rebeldes un expediente",
    "P037_R11": "con persona segura",
    "P037_R12": "que llegue cuanto antes",
    "P038_R01": "reducir a la fuerza",
    "P038_R02": "desobedientes diga usted si tiene fuerzas",
    "P038_R03": "pertrechos bastantes",
    "P038_R04": "no los tiene",
    "P038_R05": "necesite para mandarselo"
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
