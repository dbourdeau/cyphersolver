"""Rebuild key.tsv's table from the keyword in the period layout (G.H.Q. Intelligence to Tipperary No. 1 Brigade,
9 Mar 1921, Collins Papers IE-MA-CP-05-02-18 p. 18; Sharkey, BMH WS 1100 p. 9): keyword (repeats dropped) + unused
letters in alphabetical order (J omitted) to 13 letters; the remaining 12 in reverse order under the first 12; the
13th stands for itself. Prints the table and checks it against key.tsv.   python3 build_key.py MICHAEL"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; A25 = A.replace('J', '')
def layout(word):
    top = []
    for c in word.upper():
        if c in A25 and c not in top: top.append(c)
    for c in A25:
        if len(top) == 13: break
        if c not in top: top.append(c)
    bottom = sorted((c for c in A25 if c not in top), reverse=True)
    k = {c: c for c in A}
    for t, b in zip(top[:12], bottom): k[t], k[b] = b, t
    return top, bottom, k
if __name__ == '__main__':
    top, bottom, k = layout(sys.argv[1] if len(sys.argv) > 1 else 'MICHAEL')
    print(' '.join(top)); print(' '.join(bottom))
    tsv = {l.split('\t')[0]: l.split('\t')[1] for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8')
           if not l.startswith('#') and not l.startswith('cipher\t')}
    print('equals key.tsv:', all(tsv[c] == k[c].lower() for c in A))
