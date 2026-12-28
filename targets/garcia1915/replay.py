"""Mechanical replay for garcia1915 (catalogue #13001)."""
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
    "R01": "ingeniero vicente arriola",
    "R02": "alberto madero en",
    "R03": "arreglo confli[c]to civil atrayendose diversos grales",
    "R04": "emisarios sondearlo[s]",
    "R05": "cuentan ya con benavides [vi]llarreal y gutierres y al perfecciona[r] proyecto eliminaran villa dice madero",
    "R06": "arreglo con usted",
    "R07": "contar simpatia ob[r]egon",
    "R08": "cabo proyecto [to]do trance",
    "R09": "descubrir que verdaderas intenciones de",
    "R10": "rompimiento nuestros mejores jefes con ud",
    "R11": "farsa convencion militares",
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            v = parts[1].strip()
            mp[parts[0].strip()] = "" if v == "-" else v
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rid, ct = ln.split("\t", 1)
        pairs = [(ch, mp.get(ch, None)) for ch in ct.replace(" ", "")]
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
    print(f"Replayed {n_tot} cipher letters ({n_map} mapped, {n_tot - n_map} unmapped).")
