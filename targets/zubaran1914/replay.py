"""Input for docs/_replay.py. The sheets and the typed telegram (reading.txt), one line each, then the six later telegrams (reading_days.txt)."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib.util
_s = importlib.util.spec_from_file_location('zubaran1914_decode', HERE / 'decode.py')
dec = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dec)
_s = importlib.util.spec_from_file_location('zubaran1914_decode_days', HERE / 'decode_days.py')
days = importlib.util.module_from_spec(_s)
_s.loader.exec_module(days)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt, transcription_days.txt', 'reading': 'reading.txt, reading_days.txt'}


def mechanical():
    out = [(k, [dec.cipher(k, t)]) for k, t in dec.lines('transcription.txt').items()]
    for k, (day, t) in days.texts().items():
        out.append((k, [[(c, days.KEY[day][c]) for r in days.runs(t) for c in r]]))
    return out


def beside(word):
    word = re.sub(r'(?<=\[\+\])([A-Z])', r'[\1]', re.sub(r'([A-Z])(?=\[\+\])', r'[\1]', word))
    return word.replace('[+]', '')


def reading():
    out = {}
    for k, t in [*dec.lines('reading.txt').items(), *dec.lines('reading_days.txt').items()]:
        words = dec.capital(t)
        # a cipher letter left out: the letters beside it are marked, so that the gap counts as marked
        out[k] = ' '.join(beside(w) for w in words).lower()
    return out
