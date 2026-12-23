"""Adapter for docs/_replay.py: key.tsv applied to ct/passages.txt, against reading/passages.md."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import decode
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'ct/', 'reading': 'reading/'}
POLYPHONY = {}


def mechanical():
    return [(when, [[(s, (decode.letter(s)[0] or '').lower() or None) for s in g] for g in groups]) for when, _, _, groups in decode.passages()]


def reading():
    return {k: ' '.join(v) for k, v in decode.readings().items()}
