"""Descriptive check (plan item 4): which keywords, in the period layouts, give the solved key?
Sharkey layout (BMH WS 1100 p.9; also Archer WS 819 p.18 and the INTERVAL key of upstream gowna1920):
top row = keyword (repeats dropped) + unused letters in alphabetical order (J omitted) up to 13 letters;
bottom row = the remaining 12 letters in reverse alphabetical order, under the first 12; the 13th stands for itself."""
import sys
A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def sharkey(word):
    top = []
    for c in word.upper():
        if c in A25 and c not in top: top.append(c)
    if len(top) > 13: return None
    for c in A25:
        if len(top) == 13: break
        if c not in top: top.append(c)
    bottom = sorted([c for c in A25 if c not in top], reverse=True)
    k = {c: c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}
    for t, b in zip(top[:12], bottom): k[t], k[b] = b, t
    return top, bottom, k
SOLVED = 'YNMLOKIHGJFDCBEZRQXWVUTSAP'
if __name__ == '__main__':
    top, bottom, k = sharkey('PASTURE')
    print(''.join(top)); print(''.join(bottom))
    print('PASTURE layout equals solved key:', ''.join(k[c] for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ') == SOLVED)
    hits = []
    for w in open('/usr/share/dict/words'):
        w = w.strip()
        if not w.isalpha() or len(w) < 4: continue
        r = sharkey(w)
        if r and ''.join(r[2][c] for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ') == SOLVED: hits.append(w)
    print('dictionary words (/usr/share/dict/words, %s) giving the same key:' % 'web2', sorted(set(h.upper() for h in hits)))
