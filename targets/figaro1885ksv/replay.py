"""Adapter for docs/_replay.py: key.tsv (shift and partner of each retained letter) applied to notices/5918/transcription.txt.

The cipher runs on without word division, so words are counted over the reading. Units are listed in plain order (the
pairs are reversed); letter 4 (b) is set aside and has no value. `python3 targets/figaro1885ksv/replay.py` also checks
key.tsv and notices/5918/decryption.tsv against decode.py.
"""
import csv
from pathlib import Path

import decode

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/5918/transcription.txt', 'reading': 'notices/5918/reading.txt'}
LABEL = '5918'


def mechanical():
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    word = []
    for r in rows:
        if int(r['plain_index']) == 3:
            word.append((f'b{decode.OMIT}', None))          # the unexplained letter, set aside
        c, pos, sh = r['cipher_letter'], int(r['cipher_position']), int(r['shift'])
        word.append((f'{c.lower()}{pos}', chr(97 + (ord(c) - 65 - sh) % 26)))
    return [(LABEL, [word])]


def reading():
    return {LABEL: (HERE / SOURCES['reading']).read_text(encoding='utf-8')}


if __name__ == '__main__':
    mech = ''.join(v for _, v in mechanical()[0][1][0] if v)
    print(len(mech), 'letters;', mech)
    for name, lines in (('key.tsv', decode.table()), ('notices/5918/decryption.tsv', decode.decryption())):
        assert (HERE / name).read_text(encoding='utf-8') == '\n'.join(lines) + '\n', name
    print('key.tsv and decryption.tsv agree with decode.py')
