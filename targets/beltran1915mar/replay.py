"""Mechanical replay adapter for beltran1915mar."""
import re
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
    "T1_R01": "salio para esa el coronel fernando cuen",
    "T1_R02": "cien dolars",
    "T2_R01": "alfonso madero",
    "T2_R02": "de v[i]ruelas",
    "T3_R01": "atilano barrera fue asesinado",
}


def load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip().upper()] = parts[1].strip().lower()
    return mp


def mechanical():
    mp = load_key()
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or "\t" not in s:
            continue
        lbl, body = s.split("\t", 1)
        if "_R" in lbl:
            pairs = [(ch, mp.get(ch, None)) for ch in re.sub(r"[^A-Z]", "", body.upper())]
            yield lbl, [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot = sum(len(w) for _, words in mechanical() for w in words)
    print(f"Replayed {n_tot} cipher letters across {len(READINGS)} runs.")
