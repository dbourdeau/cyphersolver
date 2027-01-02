"""Adapter for docs/_replay.py: letter 14/К, the only one that is read. The fractions of words_n14k.tsv are looked up in
key.tsv (page 26) and compared with the words of reading.md. Cyrillic is written in Latin letters, one sign to one code,
because the comparison works on Latin letters. The surname is masked.
    python docs/_replay.py psrriga1912
    python targets/psrriga1912/replay.py --masked    write decryption_shown.txt: decryption.txt with the letters of names as ■"""
import pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'words_n14k.tsv', 'reading': 'words_n14k.tsv'}
LAT = dict(zip('абвгдежзіийклмнопрстуфхцчшщъыьѣэюяѳѵ',
               'a b w g d e zh z i y iy k l m n o p r s t u f kh c ch sh shch q yh yx eh eq yu ya th yv'.split()))
# the letters of names in decryption.txt: line label -> (first letter, last letter + 1)
NAMES = {'n14k 263/51.1': (0, 9), 'n6 262/10.16': (0, 7), 'n6 262/11.2': (1, 8), 'n6 262/11.3': (0, 3),
         'n7 262/6.14': (1, 8), 'n7 262/6.15': (0, 7)}


def rows(name):
    return [l.split('\t') for l in (D / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def latin(s):
    return ''.join(LAT.get(c, c) for c in s.lower())


WORDS = rows('words_n14k.tsv')
MASKED_NAMES = {('14/К', i) for i, r in enumerate(WORDS) if r[5] == 'hole'}


def mechanical():
    key = {r[1] + '/' + r[2]: r[3] for r in rows('key.tsv') if r[0] == '26'}
    return [('14/К', [[(f, latin(key[f]) if f in key else None) for f in r[4].split()] for r in WORDS])]


def reading():
    return {'14/К': ' '.join(latin(r[1]) for r in WORDS)}


if __name__ == '__main__' and '--masked' in sys.argv:
    out = ['# decryption.txt (the output of the key, unedited) with the letters of the names of persons shown as ■.']
    for l in (D / 'decryption.txt').read_text(encoding='utf-8').splitlines():
        lab, _, t = l.partition('\t')
        if lab in NAMES:
            a, b = NAMES[lab]
            l = lab + '\t' + t[:a] + '■' * (b - a) + t[b:]
        out.append(l)
    (D / 'decryption_shown.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
