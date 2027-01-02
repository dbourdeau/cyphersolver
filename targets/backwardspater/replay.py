"""Key replay adapter (docs/_replay.py)."""
import pathlib, importlib.util
H = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location('backwardspater_decode', H/'decode.py'); d = importlib.util.module_from_spec(s); s.loader.exec_module(d)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'latin7161_cipher.txt', 'reading': 'reading.txt'}
def mechanical(): return [('latin7161', [[(c, c) for c in w] for w, _ in d.W])]
def reading(): return {'latin7161': ' '.join(r for _, r in d.W)}
