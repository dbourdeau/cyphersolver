"""Adapter for docs/_replay.py: homophonic substitution key.tsv on transcription.txt against reading.md."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    key = decode.load_key()
    per_group, _ = decode.decode_all()
    units = [[(tok, key.get(tok, "").lower())] for _, toks, _ in per_group for tok in toks]
    return [("fol27", units)]


def reading():
    raw = (HERE / "reading.md").read_text(encoding="utf-8")
    lines = [l for l in raw.splitlines() if not l.lstrip().startswith("#")]
    txt = "\n".join(lines)
    txt = re.sub(r"\{[^}]*\}", " ", txt)
    return {"fol27": txt}
