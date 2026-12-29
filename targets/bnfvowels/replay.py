"""Key replay adapter (docs/_replay.py)."""
import pathlib, importlib.util, collections
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location('bnfvowels_decode', H/'decode.py'); d = importlib.util.module_from_spec(s); s.loader.exec_module(d)
DIVIDED = True
POLYPHONY = {c: [c] for c in 'bfkpx'}          # each may stand for itself; words.tsv, column self
SOURCES = {'key': 'key.tsv', 'transcription': 'words.tsv', 'reading': 'words.tsv, column reading'}
G = collections.OrderedDict()
for w in d.W: G.setdefault(w['ms'], []).append(w)
mechanical = lambda: [(m, [[(c, d.K.get(c, c)) for c in w['letters']] or [('?', None)] for w in L]) for m, L in G.items()]
# six abbreviated words where a letter that stands for itself touches the letters supplied: the bracket is widened so that the comparison sees one marked place
WIDE = {'locuplexq[ue]': 'locu[plexque]', 'p[re]positiones': '[prep]ositiones', 'p[re]positione': '[prep]ositione', 'p[re]positionib[us]': '[prep]osition[ibus]', 'p[re]po': '[prepo]', 'p[er]sonas': '[per]sonas'}
reading = lambda: {m: ' '.join('[...]' if w['reading'] == '?' else WIDE.get(w['reading'], w['reading']).replace('{}', '').replace('{', '[').replace('}', ']') for w in L) for m, L in G.items()}
