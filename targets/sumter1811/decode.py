"""Apply key.tsv to transcription.txt: python decode.py [--write]. The grades "clerk" (words written over or beside the numbers at the
time) and "duplicate" (the same words stand in clear in another copy of the letter) are used; a number with another grade, without a value, or cut off gives #. Letters written in clear inside a word are kept. A word is whole when no # is in it."""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
key = {r['number']: r['value'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['grade'] in ('clerk', 'duplicate')}
rows = [l.split(' ', 1) for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
P = r'(?:\d+|1\[1\.\.\]|[a-z]+)'
NUM = re.compile(rf'\.?{P}(?:\.{P})*\.?')
words, out = [], []
for a, x in rows:
    line = []
    for tok in x.split():
        core = tok if '[' in tok else tok.strip('(),;?&-')
        if not (re.search(r'\d', core) and NUM.fullmatch(core)):
            line.append(tok); continue
        parts = re.findall(r'1\[1\.\.\]|\d+|[a-z]+', core)
        vals = [p if p.isalpha() else key.get(p, '#').split('/')[0] for p in parts]
        joined = core.startswith('.')
        if joined: words[-1] += list(zip(parts, vals))
        else: words.append(list(zip(parts, vals)))
        line.append(('.' if joined else '') + '.'.join(v if p.isalpha() else v.upper() for p, v in zip(parts, vals)))
    out.append(a + ' ' + ' '.join(line))
whole = sum(all(v != '#' for _, v in x) for x in words)
n = sum(not p.isalpha() for x in words for p, _ in x)
head = f'# {whole} of {len(words)} words whole ({whole / len(words):.3f}); {n} numbers. CAPITALS = from the key, # = no value, small letters = clear.'
if __name__ == '__main__':
    print(head)
    for x in words:
        if any(v == '#' for _, v in x): print('hole', '.'.join(p for p, _ in x), '.'.join(v for _, v in x))
    if '--write' in sys.argv: (H / 'decryption.txt').write_text(head + '\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
