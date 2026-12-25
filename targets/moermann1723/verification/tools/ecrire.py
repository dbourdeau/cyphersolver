# writes transcription/minutes.txt and decryption/minutes.txt from the two copies, the selection and the settled lines
import sys, importlib.util
argv = sys.argv; corpus, key, sel, c1, c2, arb, ext, out = argv[1:9]
s = importlib.util.spec_from_file_location('m', argv[9]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
rd = lambda f: [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8') if l.strip() and l[0] != '#']
K = {r[0]: (r[1], r[2]) for r in rd(key)[1:]}; X = {r[0]: r[1] for r in rd(ext)[1:]}; A = {r[0]: r[1] for r in rd(arb)}
lit = lambda f: {l.split(':', 1)[0].strip(): l.split(':', 1)[1].strip() for l in open(f, encoding='utf-8') if ':' in l}
a, b = lit(c1), lit(c2)
DATE = {'031': '2 Oct 1723', '032': '2 Oct 1723', '045': 'about 6 Oct 1723', '050': 'about 6 Oct 1723', '055': 'about 6 Oct 1723', '056': 'about 6 Oct 1723', '058': 'about 6 Oct 1723', '062': '6 Oct 1723', '068': '6 Oct 1723', '069': '6 Oct 1723', '076': '9 Oct 1723', '080': '9 Oct 1723', '081G': '9 Oct 1723', '081D': '19 Oct 1723', '083': '19 Oct 1723', '086': '19 Oct 1723', '090': '23 Oct 1723', '093': '26 Oct 1723', '094': '26 Oct 1723', '095': '26 Oct 1723', '106': '7 Nov 1723 (date struck out)'}
T, D = [], []; last = None; n = k = x = u = d = 0
L = [(r[0], r[1]) for r in rd(sel)] ; L.insert([i for i, z in enumerate(L) if z[0].startswith('086G-a')][0], ('083G-a.1', None)); L.insert([i for i, z in enumerate(L) if z[0] == '083G-a.1'][0] + 1, ('083G-a.2', None))
EXTRA = {'083G-a.1': '# 413 67? 180? 220', '083G-a.2': '106 70? 17 #'}
L.sort(key=lambda z: (z[0][:3], z[0][3] == 'D'))
for i, j in L:
    v = i.split('-')[0]; w = v[:-1]; dt = DATE.get(v) or DATE[w]
    if i in EXTRA: toks = EXTRA[i].split(); fl = '  (one reading only, not in the measure)'
    elif i in A: toks = A[i].split(); fl = '  (settled)'
    else:
        r = m.accorde(m.jetons(a[i]), m.jetons(b[j])); fl = ''
        toks = ['#' if t == '#' else '[?]' if t is None else '5000' if t == '500' else t for t in r]   # the written form is 5 and two or three knots
        if '[?]' in toks: fl = f'  (copies: {a[i]} | {b[j]})'
    if v != last: T.append(f'\n# image {w} {"left" if v[-1] == "G" else "right"}, {dt}'); D.append(T[-1]); last = v
    # neighbouring marks of clear text are joined
    t2 = [t for q, t in enumerate(toks) if not (t == '#' and q and toks[q-1] == '#')]
    if t2 == ['#']: continue
    T.append(f'{i}: ' + ' '.join('{...}' if t == '#' else t for t in t2) + ('   # ' + fl.strip() if fl else ''))
    o = []
    for t in t2:
        if t == '#': o.append('{...}'); continue
        n += 1; q = t.rstrip('?')
        if t == '[?]': o.append('[?]'); u += 1
        elif q in X: o.append(f'<{X[q]}>' + ('?' if t != q else '')); x += 1
        elif q in K: o.append(K[q][0] + ('?' if t != q else '')); k += 1
        else: o.append(f'[{t}]'); d += 1
    D.append(f'{i}: ' + ' '.join(o))
open(out + '/transcription/minutes.txt', 'w', encoding='utf-8').write('# Numbers of the enciphered passages, BayHStA, Gesandtschaft Wien 145. 031G-a.1 = image 031, left page (G; D = right), strip a, line 1.\n# {...} = words in clear, not transcribed; ? = doubtful; [?] = the two copies differ (both given). Strips overlap: each line of the page is given once.\n' + '\n'.join(T) + '\n')
open(out + '/decryption/minutes.txt', 'w', encoding='utf-8').write('# Unedited output of the key. Plain = value of targets/mirandola1723/key.tsv, unchanged; <x> = value added or corrected here (key-additions.tsv, grade D); [n] = number without value; [?] = number not settled; ? = number doubtful; {...} = words in clear, not transcribed.\n' + '\n'.join(D) + '\n')
print('numbers', n, 'published key', k, 'additions', x, 'without value', d, 'not settled', u, 'distinct', len({t.rstrip('?') for l in T if not l.lstrip().startswith('#') for t in l.split('#')[0].split(':', 1)[1].split() if t[0].isdigit()}))
