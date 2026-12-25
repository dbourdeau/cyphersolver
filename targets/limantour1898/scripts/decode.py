"""Decode transcription.txt with key.tsv and count the words of 15130 and 15131.

    python3 scripts/decode.py            raw output (texts in decryption.txt)
    python3 scripts/decode.py --count    word counts from words.tsv
"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent.parent
K = {r['group']: r for r in csv.DictReader(open(D / 'key.tsv', encoding='utf8'), delimiter='\t')}
val = lambda g: re.sub(r'\(.*\)', '', K[g]['value']) if g in K and K[g]['value'] else f'[{g}]'

def decode():
    print('# Raw decryption with key.tsv. Clear words in double quotes; [n] = no value.')
    print('# Slips of the time are left: 328 and 338 for 238 (ra), 105 for 100, 148 for 248 (s), 137 for 173 (lle), 320 for 326, 45 for 115 (gi), 239 for 293 (va).')
    for line in open(D / 'transcription.txt', encoding='utf8'):
        line = line.rstrip('\n')
        if line.startswith(('#', '[')) or not line:
            if line.startswith('['): print(line)
            continue
        line = line.replace('24137', '24 137')
        out = [t if t[0] == '"' else val(t.rstrip('?')) for t in re.findall(r'"[^"]*"|\S+', line)]
        print(' '.join(out))

def count():
    for doc in ('15130', '15131'):
        n = {}
        for row in csv.reader(open(D / 'words.tsv', encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if row[0] != doc: continue
            gs = re.findall(r'\d+', re.sub(r'"[^"]*"', '', row[1]))
            order = ['clear', 'pair', 'context', 'probable', 'open']
            b = max((K[g]['basis'] for g in gs), key=order.index, default='clear')
            if '[va]' in row[2]: b = 'probable'
            n[b] = n.get(b, 0) + 1
        c = sum(n.values()) - n.get('clear', 0)
        print(doc, n, f"cipher words {c}; from period pairs only {n['pair']} ({n['pair']/c:.3f}); with context values {n['pair']+n['context']} ({(n['pair']+n['context'])/c:.3f})")

count() if '--count' in sys.argv else decode()
