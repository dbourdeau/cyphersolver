"""Key replay adapter (docs/_replay.py)."""
import pathlib, importlib.util, collections
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location('clairvauxfool_decode', H/'decode.py'); d = importlib.util.module_from_spec(s); s.loader.exec_module(d)
DIVIDED = True
POLYPHONY = {c: [c] for c in 'bfkpx'}          # each may stand for itself; words.tsv, column self
SOURCES = {'key': 'key.tsv', 'transcription': 'words.tsv', 'reading': 'words.tsv, column reading'}
G = collections.OrderedDict()
for w in d.W: G.setdefault(w['ms'], []).append(w)
def mechanical(): return [(m, [[(c, d.K.get(c, c)) for c in w['letters']] for w in L]) for m, L in G.items()]
WIDE = {'[con]ueniunt': 'ueniunt', 'p[ro]met': '[promet]', '{i}ohan[n]es': '[iohannes]'}  # con is an abbreviation sign, not a cipher letter; the name has two odd letters and is bracketed whole
def reading(): return {m: ' '.join(WIDE.get(w['reading'], w['reading']).replace('{', '[').replace('}', ']') for w in L) for m, L in G.items()}
