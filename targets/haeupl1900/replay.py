"""Replay both Maria Haeupl postcards (cat. 7260 & cat. 7261) from cards/*/transcription.txt and shared key.tsv."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "cards/7260/transcription.txt", "reading": "cards/7260/reading.md"}
DIVIDED = True
POLYPHONY = {}

def _load(sub):
    spec = importlib.util.spec_from_file_location(f"haeupl_{sub}", HERE / "cards" / sub / "replay.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def mechanical():
    out = []
    for sub in ("7260", "7261"):
        mod = _load(sub)
        for label, words in mod.mechanical():
            out.append((f"{sub}:{label}", words))
    return out

def reading():
    out = {}
    for sub in ("7260", "7261"):
        mod = _load(sub)
        for label, text in mod.reading().items():
            out[f"{sub}:{label}"] = text
    return out

if __name__ == "__main__":
    m = mechanical()
    r = reading()
    assert len(m) == len(r), f"Line count mismatch: {len(m)} vs {len(r)}"
    print(f"haeupl1900 replay OK: {len(m)} lines across cards 7260 and 7261.")
