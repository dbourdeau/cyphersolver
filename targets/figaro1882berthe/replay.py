"""Replay all 3 Le Figaro heading-5 ('Berthe') notices (1882: #8296, #8297, #8300)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTICES = ["8296", "8297", "8300"]
SOURCES = {"key": "key.tsv", "transcription": "notices/*/transcription.txt", "reading": "notices/*/reading.md"}
DIVIDED = False
POLYPHONY = {}


def _load(cid):
    spec = importlib.util.spec_from_file_location(f"berthe_{cid}", HERE / "notices" / cid / "replay.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mechanical():
    out = []
    for cid in NOTICES:
        mod = _load(cid)
        for lbl, words in mod.mechanical():
            out.append((f"{cid}:{lbl}", words))
    return out


def reading():
    out = {}
    for cid in NOTICES:
        mod = _load(cid)
        for lbl, txt in mod.reading().items():
            out[f"{cid}:{lbl}"] = txt
    return out


if __name__ == "__main__":
    m = mechanical()
    r = reading()
    assert len(m) == len(r)
    print(f"figaro1882berthe replay OK: {len(m)} lines across {len(NOTICES)} notices")
