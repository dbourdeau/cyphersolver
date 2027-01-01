"""Adapter for docs/_replay.py: the letter of 21 July 1620. A mark that no gloss shows (137^≡, zu+) has no value of its own here."""
import importlib.util, pathlib
_s = importlib.util.spec_from_file_location('bedmar_july', pathlib.Path(__file__).resolve().parent / 'letter_july.py')
J = importlib.util.module_from_spec(_s); _s.loader.exec_module(J)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_1620-07-21.tsv', 'transcription': 'transcription_1620-07-21.txt', 'reading': 'reading_1620-07-21.md'}


def mechanical():
    return [('1620-07-21', [[(g, '#' * 5 if g == '137^≡' else '#' * 7 if g == 'zu+' else J.val(g) if J.K[g] else None)] for l in J.S for g in l if g != '~' and J.K[g] != '(null)'])]


def reading():
    t = next(l for l in J.rd('reading_1620-07-21.md') if l.startswith('> '))[2:]
    return {'1620-07-21': t.replace('V.S.', 'us')}
