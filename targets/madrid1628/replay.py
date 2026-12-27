"""Key replay adapter (docs/_replay.py)."""
import pathlib, re
import importlib.util
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location('madrid1628_decode', H/'decode.py'); D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}
PARTS = ['695r', '712r', '714r', '715']
def mechanical():
    return [(p, [[(c, D.KEY.get(c)) for c in w] for r, ws in D.lines() if r.startswith(p) for w in ws if w[0] != '{']) for p in PARTS]
def reading():
    t = (H/'reading.txt').read_text(encoding='utf8')
    b = [x.split('\n', 1)[1] for x in re.split(r'(?m)^== ', t)[1:]]
    return {p: re.sub(r'\{[^}]*\}', ' ', x) for p, x in zip(PARTS, b)}
