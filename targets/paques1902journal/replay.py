"""Adapter for docs/_replay.py: key.json applied by check.py to transcription.txt, against reading.md."""
import importlib.util, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("check_" + HERE.name, HERE / "check.py")
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}


def strip_clear_and_completions(t):
    t = re.sub(r"\{[^}]*\}", " ", t)
    t = re.sub(r"\([^)]*\)", "", t)
    return t


def mechanical():
    key = check.KEY["key"]
    out = []
    for doc_id, ct in check.rows("transcription.txt"):
        words = []
        for w in strip_clear_and_completions(ct).split():
            units = [(c.lower(), key.get(c.lower())) for c in w if c.isalnum()]
            if units:
                words.append(units)
        out.append((doc_id, words))
    return out


def reading():
    return {
        doc_id: strip_clear_and_completions(txt).replace("œ", "oe")
        for doc_id, txt in check.rows("reading.md")
    }
