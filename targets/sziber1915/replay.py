"""Replay both Sziber Hungarian postcards (cat. 7187 & cat. 7188) from cards/*/transcription.txt and shared key.tsv."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "cards/7187/transcription.txt", "reading": "cards/7187/reading.md"}
DIVIDED = False
POLYPHONY = {}

def _load_key():
    k = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            a, b = line.split("	")
            k[a] = b
    return k

def mechanical():
    key = _load_key()
    out = []
    for cid in ("7187", "7188"):
        for line in (HERE / "cards" / cid / "transcription.txt").read_text(encoding="utf-8").splitlines():
            if not line.startswith("L"):
                continue
            lbl, body = line.split(":", 1)
            toks = body.strip().split()
            out.append((f"{cid}:{lbl.strip()}", [[(t, key.get(t)) for t in toks]]))
    return out

def reading():
    out = {}
    for cid in ("7187", "7188"):
        for line in (HERE / "cards" / cid / "reading.md").read_text(encoding="utf-8").splitlines():
            if line.startswith("# @L"):
                lbl, txt = line[3:].split(":", 1)
                out[f"{cid}:{lbl.strip()}"] = txt.strip()
    return out

if __name__ == "__main__":
    m = mechanical()
    r = reading()
    assert len(m) == len(r), f"Line mismatch: {len(m)} vs {len(r)}"
    print(f"sziber1915 replay OK: {len(m)} lines across cards 7187 and 7188.")
