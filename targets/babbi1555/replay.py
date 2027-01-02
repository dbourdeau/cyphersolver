"""Adapter for docs/_replay.py: the two pages of round 4, 445 c. 386r and 402 A c. 675r, with our key alone (round4/key.tsv).
Gabbrielli's table of 1865 is not used here. The word division is that of round4/reading/words_*.txt; a letter that no key gives
is in [ ], and # is a sign without a value or not seen. The two leaves of lead 2330 are not replayed.
    python docs/_replay.py babbi1555"""
import importlib.util, pathlib, re
D = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('babbi_round4', D / 'round4' / 'round4.py')
R4 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(R4)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'round4/key.tsv', 'transcription': 'round4/transcription_*.txt', 'reading': 'round4/reading/words_*.txt'}
LAB = {'.': 'below', '^': 'above'}


def sign(t):
    """One sign of the word table ('38^', '3.', '19', '59?') and its value in the key; None when the key has none."""
    unseen = t.endswith('?') and 'Z' in t
    t = t.rstrip('?')
    v = None if unseen else R4.KEY.get((t.rstrip('.^'), LAB.get(t[-1], 'none')))
    return t, v[0] if v else None


def mechanical():
    return [(p, [[sign(t) for t in w[2].split()] for w in R4.words(p)]) for p in R4.PAGES]


def reading():
    return {p: ' '.join(re.sub(r'\{([^}]*)\}', r'[\1]', w[1]) for w in R4.words(p)) for p in R4.PAGES}
