"""Adapter for docs/_replay.py: the 1713-1714 key (verification/key_v1.tsv) with the values taken from the 1723 gloss
(key_1723_gloss.tsv) applied to the corrected transcription of images 0140-0143 (transcription_1723.txt), against the
run-by-run reading (reading_1723_runs.tsv). Codes with no value that the gloss confirms: 166, 170 (the clerk's figures
where the alphabetical table has 266 ta and 270 tu) and 461 (nothing in the gloss answers to it)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'verification/key_v1.tsv + key_1723_gloss.tsv', 'transcription': 'transcription_1723.txt',
           'reading': 'reading_1723_runs.tsv'}
OPEN = {'166', '170', '461'}


def load_key():
    k = {}
    for name in (os.path.join('verification', 'key_v1.tsv'), 'key_1723_gloss.tsv'):
        for line in open(os.path.join(HERE, name), encoding='utf-8'):
            p = line.rstrip('\n').split('\t')
            if p[0].isdigit():
                k[p[0]] = p[1] if len(p) > 1 else ''
    return k


def runs():
    for line in open(os.path.join(HERE, 'transcription_1723.txt'), encoding='utf-8'):
        if line.startswith('#') or ':' not in line:
            continue
        label, body = line.split(':', 1)
        yield label.strip(), body.split()


def mechanical():
    k = load_key()
    return [(label, [[(c, None if c in OPEN else k.get(c)) for c in codes]]) for label, codes in runs()]


def reading():
    out = {}
    for line in open(os.path.join(HERE, 'reading_1723_runs.tsv'), encoding='utf-8'):
        if line.startswith('#') or '\t' not in line:
            continue
        a, b = line.rstrip('\n').split('\t', 1)
        out[a] = b
    return out


if __name__ == '__main__':
    k = load_key()
    lines = ['# Images 0140-0143, run by run: verification/key_v1.tsv plus key_1723_gloss.tsv applied to transcription_1723.txt.',
             '# [n] = no confirmed value; nulls (60-102, 300-399) print nothing. Written by replay.py.', '']
    for label, codes in runs():
        lines.append(f'{label}: ' + ''.join(f'[{c}]' if c in OPEN or c not in k else k[c] for c in codes))
    open(os.path.join(HERE, 'decryption_1723_full.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    n = [c for _, codes in runs() for c in codes]
    print(len(n), 'codes;', sum(c in OPEN or c not in k for c in n), 'without a confirmed value;', len(set(n)), 'distinct')
