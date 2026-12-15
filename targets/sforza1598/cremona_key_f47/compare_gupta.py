"""compare_gupta.py : value-by-value comparison of Prabal Gupta's ciphertext-only key for R5522 (labels local to the page)
with the Albertoni 97 f. 47 sheet as read blind by H1 and H2. Rows where Gupta's sign count equals the reader's token count
are paired sign by sign; each Gupta label gets the reader's majority shape name; that shape's value on the sheet (the reader's
own key reading) is compared with Gupta's value. usage: python -I compare_gupta.py <gupta_folder> <reader> <key> <letter>"""
import sys, re, csv, collections
g, rd, keyf, letf = sys.argv[1:5]
rows = {int(l.split()[0][1:]): l.split()[1:] for l in open(g + '/transcription/R5522_p1_signs.txt') if l.startswith('C')}
gk = {r['label']: r['value'] for r in csv.DictReader(open(g + '/key/R5522_p1_key.tsv'), delimiter='\t')}
key = {}
for l in open(keyf):
    if l.startswith('#') or '\t' not in l: continue
    v, s = l.rstrip('\n').split('\t', 1); v = v.split('?')[0].strip().lower(); s = ' '.join(x.split('|')[0].rstrip('?') for x in s.split())
    v = 'NULL' if v.startswith('null') else ('u' if v == 'v' else v)
    key.setdefault(s, v)
lines = collections.defaultdict(list)
for l in open(letf):
    if ':' not in l or l.startswith('#'): continue
    k, v = l.split(':', 1); v = re.sub(r'<clear>.*?</clear>', ' ', v)
    lines[int(k.strip()[1:3])] += [x.split('|')[0].rstrip('?') for x in v.split() if x not in ('.', '|', '/', ':', '-')]
pairs = collections.defaultdict(collections.Counter); used = []
for n, a in rows.items():
    b = lines.get(n, [])
    if len(a) != len(b): continue
    used.append(n)
    for x, y in zip(a, b): pairs[x][y] += 1
agree = differ = nokey = 0; out = []
for lab, c in sorted(pairs.items(), key=lambda kv: -sum(kv[1].values())):
    shape, n = c.most_common(1)[0]; tot = sum(c.values()); gv = gk.get(lab, '?')
    sv = key.get(shape, '-')
    gvn = 'NULL' if gv == '·' else gv
    st = 'agree' if sv == gvn else ('not on sheet as read' if sv == '-' else 'differ')
    if st == 'agree': agree += tot
    elif st == 'differ': differ += tot
    else: nokey += tot
    out.append((lab, tot, gv, shape, '%d/%d' % (n, tot), sv, st))
print('rows paired:', used)
print('label\ttokens\tGupta value\treader shape\tshape share\tsheet value\tverdict')
for o in out: print('\t'.join(map(str, o)))
print('tokens: agree %d, differ %d, shape not on the sheet as read %d' % (agree, differ, nokey))
