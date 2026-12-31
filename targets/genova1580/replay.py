"""Replay for docs/_replay.py: the thirty-nine letters of 1581, by mendoza1581/replay.py, the eighteen of 1582, by mendoza1582/replay.py, and
eighteen of 1580, by mendoza1580/replay.py (the key over the transcriptions, against the readings). No. 183 of 1580 has its own count: scripts/build.py, COUNTS.txt."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(folder):
    s = importlib.util.spec_from_file_location('replay_' + folder, HERE / folder / 'replay.py')
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


_a, _b, _c = _load('mendoza1581'), _load('mendoza1582'), _load('mendoza1580')
DIVIDED, POLYPHONY = _a.DIVIDED, {**_a.POLYPHONY, **_b.POLYPHONY, **_c.POLYPHONY}
SOURCES = {'key': 'mendoza1581/key.tsv, mendoza1581/key-additions.tsv; for 1582 and 1580 also mendoza1582/key-additions.tsv',
           'transcription': 'mendoza1581/transcription_NNN.txt, mendoza1582/transcription_NNN.txt, mendoza1580/transcription_NNN.txt',
           'reading': 'mendoza1581/reading_NNN.md, mendoza1582/reading_NNN.md, mendoza1580/reading_NNN.md'}


def mechanical():
    return _a.mechanical() + [('1582-' + n, rows) for n, rows in _b.mechanical()] + [('1580-' + n, rows) for n, rows in _c.mechanical()]


def reading():
    return {**_a.reading(), **{'1582-' + n: t for n, t in _b.reading().items()},
            **{'1580-' + n: t for n, t in _c.reading().items()}}
