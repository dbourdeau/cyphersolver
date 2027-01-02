"""Replay for docs/_replay.py: the replay.py of each folder that has one, one after the other: mendoza1580 (twenty-eight letters), mendoza1581
(forty-four), mendoza1582 (twenty-six), idiaquez1577 (Sfondrato and Padilla 1581, Doria 1577), farnese1580 and
doria1578_1581 (Philip II to Doria 1578, Doria 1581). Every label begins with the name of its folder.
Not replayed here: Mendoza's letter of 27 November 1580, no. 183 (scripts/build.py, COUNTS.txt), the ambassadors' letter 1410,115 (idiaquez1577/scripts/check_marks.py and
idiaquez1577/dudout/images_3_6/scripts/count.py), Pérez (perez1578), Alcañices (alcanices1580/decode.py --check) and the letter to Vargas Mexía (vargasmexia1578/decode.py --check)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBS = {}
for _n in ('mendoza1580', 'mendoza1581', 'mendoza1582', 'idiaquez1577', 'farnese1580', 'doria1578_1581'):
    _s = importlib.util.spec_from_file_location('replay_' + _n, HERE / _n / 'replay.py')
    SUBS[_n] = importlib.util.module_from_spec(_s)
    _s.loader.exec_module(SUBS[_n])
DIVIDED = False                                          # as in every folder
POLYPHONY = {k: v for m in SUBS.values() for k, v in m.POLYPHONY.items()}
assert not any(m.DIVIDED for m in SUBS.values())
SOURCES = {f'{k} {n}': ', '.join(x[3:] if x.startswith('../') else f'{n}/{x}' for x in v.split(', ')) for n, m in SUBS.items() for k, v in m.SOURCES.items()}


def mechanical():
    return [(f'{n} {d}', rows) for n, m in SUBS.items() for d, rows in m.mechanical()]


def reading():
    return {f'{n} {d}': text for n, m in SUBS.items() for d, text in m.reading().items()}
