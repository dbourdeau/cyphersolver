"""The letter of 21 July 1620: key_1620-07-21.tsv on transcription_1620-07-21.txt, and the count of words.
    python letter_july.py            write decryption_1620-07-21.txt
    python letter_july.py --check    compare with it and print the count"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8').splitlines()
K = {r[0]: r[1] for r in (l.split('\t') for l in rd('key_1620-07-21.tsv')[1:])}
S = [l.split() for l in rd('transcription_1620-07-21.txt') if l[0] != '#']
val = lambda g: '' if g == '~' or K[g] == '(null)' else K[g] or '\u00b7'

if __name__ == '__main__':
    out = '# Output of key_1620-07-21.tsv, not corrected. \u00b7 = sign with no value.\n' + '\n'.join(' '.join(x for x in map(val, l) if x) for l in S) + '\n'
    f = H / 'decryption_1620-07-21.txt'
    if '--check' in sys.argv:
        same = f.read_text(encoding='utf-8') == out; print('same' if same else 'DIFFERS')
        if not same: sys.exit(1)
    else: f.write_text(out, encoding='utf-8', newline='\n')
    W = [x for x in next(l for l in rd('reading_1620-07-21.md') if l.startswith('> '))[2:].split() if re.search(r'\w|\.\.\.', x)]
    h = sum('[' in x for x in W)
    print(f'{sum(len(l) for l in S)} signs; {len(W)} words, {h} holes, {len(W) - h} read ({(len(W) - h) / len(W):.1%})')
