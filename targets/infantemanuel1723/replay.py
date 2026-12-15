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
    evidence = FOLDER / 'evidence'
    prediction = edition.load_key(evidence, 'PHASE1_FROZEN_KEY.json')
    prediction.update(edition.load_key(evidence, 'CONTEXT_FROZEN_KEY.json'))
    observed = {}
    for line in (evidence / 'D.external_gloss.tsv').read_text().splitlines():
        if line.startswith('#') or not line.strip():
            continue
        _, sign, gloss, _ = line.split('\t')
        assert observed.setdefault(sign, gloss) == gloss
    common = observed.keys() & prediction.keys()
    exact = sum(observed[sign] == prediction[sign] for sign in common)
    assert (len(observed), len(common), exact) == (74, 56, 46)
    print('External gloss: 46/56 predictions agree on 74 legible distinct signs.')
