"""Mechanical replay adapter for montenegro1828."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {
    "G01": "sacar",
    "G02": "de la",
    "G03": "bahia",
    "G04": "de la",
    "G05": "habana",
    "G06": "buqu[e]s",
    "G07": "correos",
    "G08": "correspondencia",
    "G09": "bordo",
    "G10": "deje",
    "G11": "propiedad",
    "G12": "el",
    "G13": "corzo",
    "G14": "la",
    "G15": "marina",
    "G16": "republica",
    "G17": "el",
    "G18": "mando",
    "G19": "grado",
    "G20": "subalterno",
    "G21": "el",
    "G22": "y",
    "G23": "los",
    "G24": "de la",
    "G25": "carga",
    "G26": "a bordo",
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip().lower()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or "\t" not in s:
            continue
        lbl, body = s.split("\t", 1)
        if lbl.startswith("G"):
            pairs = [(t, mp.get(t, None)) for t in body.split()]
            yield lbl, [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot = sum(len(w) for _, words in mechanical() for w in words)
    print(f"Replayed {n_tot} number tokens across {len(READINGS)} dashed groups.")
