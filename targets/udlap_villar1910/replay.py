"""Adapter for docs/_replay.py on udlap_villar1910 (folio 2672)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "texts/2672_transcription.txt",
    "reading": "words.tsv (set into texts/2672_reading.md)",
}


def mechanical():
    K = decode.key()
    return [(decode.DOC, [[(u, decode.fold(K[u]) if u in K else None) for u in decode.units()]])]


def reading():
    return {decode.DOC: " ".join(w["reading"] for w in decode.rows("words.tsv"))}
