"""Check a readings TSV (folio, line, cipher, plain, note) against the next-consonant key: every written letter, taken either as itself or,
for b f k p x, as a e i o u, must occur in order inside the expanded plain word. usage: python -X utf8 check_reading.py file.tsv"""
import sys, unicodedata
K = dict(zip('bfkpx', 'aeiou')); n = ok = 0
for l in open(sys.argv[1], encoding='utf8'):
    if l[0] == '#' or not l.strip(): continue
    r = l.rstrip('\n').split('\t'); n += 1
    c = [x for x in unicodedata.normalize('NFD', r[2].lower()) if x.isalpha() and x.isascii()]; p = [x for x in r[3].lower().replace('v', 'u').replace('j', 'i') if x.isalpha()]
    # states: how far into the plain word the written letters may have got
    S = {0}
    for x in c: S = {i + 1 for s in S for i in range(s, len(p)) if p[i] in (x.replace('v', 'u').replace('j', 'i'), K.get(x, x))}
    ok += bool(S)
    if not S: print('no fit:', *r[:4])
print(n, 'words', ok, 'fit the key')
