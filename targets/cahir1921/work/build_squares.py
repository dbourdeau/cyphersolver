"""Build the two files the searches read: quad.bin (from an English 4-gram table, quadgrams.json) and keys_pf.tsv (the Playfair
square of every word of a word list, each square once). None of these is committed. quadgrams.json is the table of nenagh1921 and
aerial1921: {"q": {4-gram: log10 probability}, "floor": value}; sha256 f13c7d69415b0b12816664c9457b9896e3d40854ccc1c6451b82b8be75c8754e.
usage: python3 build_squares.py wordlist_all.txt      (the word list comes from wordlist.py)"""
import json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
D = json.load(open(os.path.join(HERE, 'quadgrams.json'))); Q = D['q']; FL = D['floor']
with open(os.path.join(HERE, 'quad.bin'), 'wb') as f:
    for a in A:
        for b in A:
            for c in A: f.write(struct.pack('26f', *[Q.get(a+b+c+d, FL) for d in A]))
seen = {}
for w in (l.strip().upper() for l in open(sys.argv[1])):
    sq = [c for c in dict.fromkeys(w.replace('J', 'I')) if c in A25]
    if sq: seen.setdefault(''.join(sq + [c for c in A25 if c not in sq]), w)
with open(os.path.join(HERE, 'keys_pf.tsv'), 'w') as f: f.write(''.join(f'{k}\t{v}\n' for k, v in seen.items()))
print(len(seen), 'squares')
