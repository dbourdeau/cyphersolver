"""Key replay for Wolfenbüttel Cod. Guelf. 80.4 Aug. 8°, f. 105r (Cat. #3897)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {
    "L01": "mercuri[u]m",
    "L02": "sulphurem",
    "L03": "salem",
    "L04a": "iat",
    "L04b": "solum",
    "L05a": "arso",
    "L05b": "e[t]",
    "L05c": "soluit[ur]",
    "L06": "sulpur",
}

def load_key():
    mp = {}
    for line in (HERE / "../key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        k, v, _ = line.split("	")
        mp[k] = v
    return mp

def mechanical():
    mp = load_key()
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        label, body = [x.strip() for x in line.split("|", 1)]
        units = [(s, mp.get(s)) for s in body.split()]
        out.append((label, [units]))
    return out

def reading():
    return dict(READINGS)
