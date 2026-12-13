"""Replay the sign-aligned diplomatic reading, before the listed image corrections."""
from pathlib import Path
import sys

FOLDER = Path(__file__).resolve().parent
sys.path.insert(0, str(FOLDER.parent / 'foyos1697'))
import edition
sys.path.pop(0)

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'letters/*/basis.json (alignment_key)', 'transcription': 'letters/*/audit-transcription.tsv when present, otherwise transcription.tsv', 'reading': 'letters/*/words.tsv (segmented)'}


def mechanical():
    return edition.mechanical(FOLDER)


def reading():
    return {label: row['segmented'] for label, _, _, row in edition.alignment(FOLDER)}


if __name__ == '__main__':
    edition.verify(FOLDER)
