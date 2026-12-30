"""Mechanical replay adapter for montenegro1828 (CCXVIII.3.208, CCXVIII.3.179, CCXVIII.2.136)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt, transcription_3179.txt, transcription_2136.txt",
    "reading": "reading.md, reading_3179.md, reading_2136.md",
}

DOC_SPECS = [
    (
        "3.208",
        "transcription.txt",
        {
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
        },
    ),
    (
        "3.179",
        "transcription_3179.txt",
        {
            "G01": "casos",
            "G02": "estraordinarios",
            "G03": "",
            "G04": "principiado",
            "G05": "sobre",
            "G06": "cuba",
            "G07": "la",
            "G08": "compra",
            "G09": "embarcaciones",
            "G10": "oficiales",
        },
    ),
    (
        "2.136",
        "transcription_2136.txt",
        {
            "G01": "en",
            "G02": "cifra",
            "G03": "se[a]n",
            "G04": "mas",
            "G05": "dificiles",
            "G06": "los",
            "G07": "numeros",
            "G08": "nada",
            "G09": "significan",
            "G10": "en lo",
            "G11": "escrito",
            "G12": "interceptarlas",
        },
    ),
]


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip().lower()
    return mp


def mechanical():
    mp = load_key()
    for tag, fname, _ in DOC_SPECS:
        for ln in (HERE / fname).read_text(encoding="utf-8").splitlines():
            s = ln.strip()
            if not s or s.startswith("#") or "\t" not in s:
                continue
            lbl, body = s.split("\t", 1)
            if lbl.startswith("G"):
                pairs = [(t, mp.get(t, None)) for t in body.split()]
                yield f"{tag}:{lbl}", [pairs]


def reading():
    out = {}
    for tag, _, rmap in DOC_SPECS:
        for lbl, val in rmap.items():
            out[f"{tag}:{lbl}"] = val
    return out


if __name__ == "__main__":
    n_tot = sum(len(w) for _, words in mechanical() for w in words)
    print(f"Replayed {n_tot} number tokens across {len(reading())} dashed groups (3 documents).")
