"""Decode transcription_1906.txt with key_1906.tsv, and count the words of reading_1906.md.

    python scripts/decode_1906.py            writes decryption_1906.txt (the unedited output of the key)
    python scripts/decode_1906.py --check    makes it again and compares, checks the reading and the 1898 table, counts"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent.parent
tsv = lambda n: {r['group']: r for r in csv.DictReader(open(D / n, encoding='utf-8'), delimiter='\t')}
K = tsv('key_1906.tsv'); out = ['# Output of key_1906.tsv, not corrected. Clear words in double quotes; [n] = no value.']
plain = {}
for l in (D / 'transcription_1906.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#'): continue
    if l.startswith('['): doc = l[1:l.index(']')]; out.append(l); continue
    ts = re.findall(r'"[^"]*"|\S+', l)
    dec = [t if t[0] in '"/' else K[t]['value'] or f'[{t}]' for t in ts]
    out.append(' '.join(dec)); plain[doc] = ''.join(x for x in dec if x[0] not in '"/')
out = '\n'.join(out) + '\n'; f = D / 'decryption_1906.txt'
if '--check' not in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
bad = f.read_text(encoding='utf-8') != out; print('decryption_1906.txt', 'DIFFERS' if bad else 'same')
old = tsv('key.tsv'); n = m = 0
for g, r in K.items():
    o = old.get(str(int(g) - 21), {}).get('value')
    if o and r['value']: n += 1; m += re.sub(r'\(.*\)', '', o) == r['value']
print(f'values also in key.tsv, 21 lower: {n}, the same: {m}')
S = M = 0
flat = lambda s: re.sub('[^a-zñ0-9]', '', s.lower().translate(str.maketrans('áéíóú', 'aeiou')))
for part in (D / 'reading_1906.md').read_text(encoding='utf-8').split('\n## ')[1:]:
    doc = part[:part.index(':')]; ws = ' '.join(re.findall('⟦([^⟧]*)⟧', part)).split()
    h = sum('{' in w or '[' in w for w in ws); S += len(ws); M += h
    pat = ''.join('.{1,12}?' if '{' in w else re.escape(flat(w)) for w in ws)      # a word in { } is a hole: not compared
    ok = re.fullmatch(pat, flat(plain[doc])) is not None; bad |= not ok
    print(doc, 'reading agrees' if ok else 'reading DIFFERS', f'{len(ws)} cipher words, {h} holes, {(len(ws) - h) / len(ws):.3f}')
print(f'all: {S - M} of {S}'); sys.exit(bad)
