"""Re-derive texts/<item>_decryption.txt from texts/<item>_transcription.txt and the shift in its header, and report
whether the result matches the file. A group is moved back by the shift when the decryption file gives it in lower
case (the enciphered groups); clear words, the indicator and the code words after APARTE are kept as typed.

  python scripts/decrypt.py          check every text
"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent.parent
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def back(g, k):
    return ''.join(A[(A.index(c) - k) % 26] if c in A else c for c in g).lower()
bad = 0
for t in sorted((HERE / 'texts').glob('*_transcription.txt')):
    item = t.name.split('_')[0]
    tl = t.read_text(encoding='utf8').splitlines()
    dl = (HERE / 'texts' / f'{item}_decryption.txt').read_text(encoding='utf8').splitlines()
    k = int(re.search(r'Shift \+(\d+)', tl[1]).group(1))
    tb = [l for l in tl if not l.startswith('#')]; db = [l for l in dl if not l.startswith('#')]
    n = 0
    for a, b in zip(tb, db):
        for x, y in zip(a.split(), b.split()):
            if y.islower() and back(x, k) != y:
                n += 1
    print(item, 'shift', k, 'ok' if n == 0 and len(tb) == len(db) else f'{n} groups differ')
    bad += n
sys.exit(1 if bad else 0)
