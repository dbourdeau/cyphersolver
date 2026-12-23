"""Key replay adapter for montauti1696 (docs/_replay.py).

The figures run on, so words are counted over the reading (DIVIDED = False). mechanical(): for each letter the numbers in
decryption/letter_NN_numbers.tsv, in order, each with the value key/key.tsv gives it (an open code has none; 500 and 600
are nulls and left out; a figure the division leaves over is listed with a ? and the value of that single figure). The
division is the one the strict count finds (scripts/strict2.py, written out by scripts/divide.py): every number in it is a
number of the system, a dotted figure counted once or twice as the rules allow. A word code is given in the form the
reading uses when the key lists that form (di/del/della, il/la, quello/quella...).
reading(): the cipher passages (between ‹ ›) of reading/letter_NN.md; clear text is left out on both sides.
"""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}                                   # a word code may change its final vowel (key/key_v5.json _rules, inflection)
for _l in open(os.path.join(HERE, 'key', 'key.tsv'), encoding='utf-8'):
    _p = _l.rstrip('\n').split('\t')
    if len(_p) > 1 and _p[0].isdigit() and len(_p[1]) > 2 and ' ' not in _p[1] and _p[1][-1] in 'aeio':
        POLYPHONY[_p[0]] = [_p[1][:-1] + v for v in 'aeio' if v != _p[1][-1]]
SOURCES = {'key': 'key/key.tsv', 'transcription': 'transcriptions/<folio>.txt, divided in decryption/letter_NN_numbers.tsv',
           'reading': 'reading/letter_NN.md'}


def _letters():
    return sorted(int(f[7:9]) for f in os.listdir(os.path.join(HERE, 'reading')) if re.fullmatch(r'letter_\d\d\.md', f))


def mechanical():
    out = []
    for no in _letters():
        word = []
        for r in csv.reader(open(os.path.join(HERE, 'decryption', f'letter_{no:02d}_numbers.tsv'), encoding='utf-8'),
                            delimiter='\t'):
            if not r or r[0].startswith('#'):
                continue
            num, val, step = r[0], r[1], r[2]
            if step == 'dd':
                word.append((num, None)); continue
            if step == 'null' and num in ('500', '600'):
                continue
            word.append((num, val if val != '' else None))
        out.append((f'letter {no}', [word]))
    return out


def reading():
    R = {}
    for no in _letters():
        txt = open(os.path.join(HERE, 'reading', f'letter_{no:02d}.md'), encoding='utf-8').read()
        txt = '\n'.join(l for l in txt.splitlines() if not l.startswith('#'))
        R[f'letter {no}'] = ' '.join(re.findall(r'‹(.*?)›', txt, re.S)).replace('†', '')
    return R
