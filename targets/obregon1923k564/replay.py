"""Mechanical replay for obregon1923k564."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'M': ['b']}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

READINGS = {'R01': 'hase producido movimiento tan intenso que suscrito ha creido conveniente abreviar un poco remocion jefatura operaciones y general serrano hara aclaracion prensa sobre solicitud que us[t]ed elevo para ser removido y que ejecutivo no obstante h[a]berle ratificado su confianza acepto en vista motivos en que fundol[a]'}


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
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        if "\t" in ln:
            lbl, body = ln.split("\t", 1)
            if lbl.startswith("R"):
                if DIVIDED:
                    words = []
                    for w in body.split():
                        pairs = [(ch, mp.get(ch, None)) for ch in re.sub(r"[^A-ZÑ]", "", w.upper())]
                        if pairs:
                            words.append(pairs)
                    yield lbl, words
                else:
                    pairs = [(ch, mp.get(ch, None)) for ch in re.sub(r"[^A-ZÑ]", "", body.upper())]
                    yield lbl, [pairs]


def reading():
    return dict(READINGS)


if __name__ == "__main__":
    n_tot, n_map = 0, 0
    for _, words in mechanical():
        for pairs in words:
            for c, p in pairs:
                n_tot += 1
                if p is not None:
                    n_map += 1
    print(f"Replayed {n_tot} tokens ({n_map} mapped).")
