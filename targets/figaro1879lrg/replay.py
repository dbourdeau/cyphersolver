"""Replay all 11 Le Figaro L. R. G. notices (1879-1882) under targets/figaro1879lrg/notices/."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTICES = ["5845", "5849", "5851", "5853", "5856", "5862", "5863", "5566", "5740", "5741", "5742"]
SOURCES = {"key": "key.tsv", "transcription": "notices/*/transcription.txt", "reading": "notices/*/reading.md"}
DIVIDED = True
POLYPHONY = {}

def _load(cid):
    spec = importlib.util.spec_from_file_location(f"lrg_{cid}", HERE / "notices" / cid / "replay.py")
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
    assert len(m) == len(r), f"Mismatch {len(m)} vs {len(r)}"
    print(f"figaro1879lrg replay OK: {len(m)} lines across {len(NOTICES)} notices.")
