# minutes.py DOSSIER : lecture des trois minutes completes. Chaque nombre de la lecture est aligne sur les deux copies aveugles ; classes et comptes calcules
import re, csv, math, os, sys, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import norm, pages
from table import table, alt, eq
D = sys.argv[1]; T = table(D); K = {}
for f in ('corpus/cle-torring1718.tsv', 'corpus/ajouts-2.tsv'):
    for r in csv.reader(open(f'{D}/{f}', encoding='utf-8'), delimiter='\t'):
        if r and r[0].isdigit(): K[r[0]] = (re.sub(r' ?\(.*', '', r[1]), r[2])
def copie(fs):
    p = {}
    for f in fs: p.update({k: v for k, v in marges(f).items()})
    return p
def marges(f):
    """nombres d'une page, ajouts et renvois compris, barres exclus"""
    out = {}
    for l in open(f'{D}/copies/{f}', encoding='utf-8'):
        if l[0] == '#' or ':' not in l: continue
        r, t = l.split(':', 1); t = re.sub(r'\{[^}]*\}', ' ', t); t = re.sub(r'\[barre:[^\]]*\]', ' ', t)
        out.setdefault(r.split('.')[0].strip(), []).extend(x.replace('w', '8') for x in re.findall(r'[0-9w_?]+', re.sub(r'=\S+', '', t)) if re.search(r'\d|w', x))
    return out
A, B = copie(('c-a.txt', 'm1-a.txt', 'm2-a.txt')), copie(('c-b.txt', 'm1-b.txt', 'm2-b.txt'))
P = {'17': '029D 030G 030D 031G 031D 032G', '21': '071D 072G 072D 073G 073D 074G', '271': '271G 271D', '361': '361D', '24': '067D 068G 068D 069G 069D 070G 070D'}
S = re.split(r'(?m)^## ', open(f'{D}/lecture/minutes-src.txt', encoding='utf-8').read())[1:]
o = ['# Reading, made by outils/minutes.py from minutes-src.txt', '', '*clear in the minute* ; plain = sure (both blind copies agree and every value is glossed, or stands on the sheet in The Hague) ; {probable} ; [restored] ; ‹open›', '']; ec = []; tot = {}; dis = []
def compose(w, nums):
    """le mot est-il exactement la suite des valeurs ? rend (exact, tout glose A/B, tout confirme)"""
    s = {norm(w)}; g = c = True
    for x in nums:
        n = x.strip(','); v = K.get(n); t = T.get(int(n)+27); vs = set()
        if v: vs.add(norm(v[0]))
        ok = bool(v) and (v[1] in 'AB' or eq(v[0], t))
        g &= bool(v) and v[1] in 'AB'
        if not ok:
            vt = alt(t) if t else set(); vs2 = {y[len(z):] for y in s for z in vt if z and y.startswith(z)}
            c &= bool(vs2) or ok; vs |= vt
        r = set()
        for y in s:
            for z in vs:
                if z and y.startswith(z): r.add(y[len(z):])
                elif ',' in x and z:
                    for q in range(len(z)-1, 0, -1):
                        if y.startswith(z[:q]): r.add(y[q:])
                elif "'" in w and z[:-1] and y.startswith(z[:-1]): r.add(y[len(z)-1:])
        s = r
    return '' in s, g, c
for bloc in S:
    tit, txt = bloc.split('\n', 1); j = tit[:2] if tit[0] in '12' else tit[15:18]; W = re.findall(r'<([\d.,]+)\|([^>]*)>', txt); N = [n.strip(',') for w in W for n in w[0].split('.')]
    ok = []
    for C in (A, B):
        c = [x for p in P[j].split() for x in C.get(p, [])]; h = [None]*len(N)
        for tag, a, a2, b, b2 in difflib.SequenceMatcher(None, N, c, autojunk=False).get_opcodes():
            if tag == 'equal': h[a:a2] = c[b:b2]
            else:
                dis.append((j, tag, '.'.join(N[a:a2]), '.'.join(c[b:b2])))
        ok.append([x is not None for x in h])
    both = [x and y for x, y in zip(*ok)]; i = 0; cnt = {'a': {}, 'b': {}}
    def mot(m):
        global i
        ns = m[1].split('.'); w = m[2]; f = all(both[i:i+len(ns)]); i += len(ns); pers = int(ns[0].strip(',')) >= 723
        if w == '?': cl = ('open',)*2; r = f'‹{m[1]}›'
        elif pers: cl = ('named',)*2; r = '{'+w+'}'
        elif '[' in w: cl = ('restored',)*2; r = w
        else:
            e, g, c = compose(w, ns)
            if not e: ec.append((j, w, m[1], [K.get(n.strip(','), ('-',))[0] for n in ns], [T.get(int(n.strip(','))+27) for n in ns]))
            cl = ('sure' if f and e and g and ',' not in m[1] else 'probable', 'sure' if f and e and c and ',' not in m[1] else 'probable'); r = w if cl[1] == 'sure' else '{'+w+'}'
        for q, x in zip('ab', cl): cnt[q][('person ' if pers else '')+x] = cnt[q].get(('person ' if pers else '')+x, 0)+1
        return r
    o += ['## '+tit, '', re.sub(r'<([\d.,]+)\|([^>]*)>', mot, re.sub(r'\{([^}]*)\}', r'*\1*', txt)).strip(), '']; assert i == len(N)
    n = len(W); t3 = lambda a, b: f'{a}/{b} = {math.floor(1000*a/b)/1000:.3f}'
    for q in 'ab':
        c = cnt[q]; pp = sum(v for k, v in c.items() if k[0:6] == 'person'); s = c.get('sure', 0); pr = c.get('probable', 0); nm = c.get('person named', 0)
        print(tit[:18], q, f'words {n} (persons {pp}) ; sure {t3(s, n-pp)} ; sure+probable {t3(s+pr, n-pp)} without persons ; all, named persons included {t3(s+pr+nm, n)} ; restored {c.get("restored",0)} open {c.get("open",0)} persons open {c.get("person open",0)}')
    print(f'   numbers {len(N)}, same in both copies {sum(both)}, copy A {sum(ok[0])}, copy B {sum(ok[1])}')
U = {}
for w, _ in re.findall(r'<([\d.,]+)\|([^>]*)>', open(f'{D}/lecture/minutes-src.txt', encoding='utf-8').read()):
    for n in w.split('.'):
        n = n.strip(','); v = K.get(n)
        if int(n) < 723 and not (v and v[1] in 'AB'): U[int(n)] = (v[0] if v else '-', {'C': 'torring1718, deduced there', 'D': 'deduced here before the sheet was opened'}.get(v[1], v[1]) if v else 'sheet only', T.get(int(n)+27, '-'), 'yes' if v and eq(v[0], T.get(int(n)+27)) else 'no' if v else '-')
open(f'{D}/lecture/added_values.tsv', 'w', encoding='utf-8').write('number\tvalue\tbasis\tsheet in The Hague (number + 27)\tsame\n'+''.join(f'{k}\t'+'\t'.join(v)+'\n' for k, v in sorted(U.items())))
open(f'{D}/lecture/minutes_fr.md', 'w', encoding='utf-8').write('\n'.join(o))
if '-v' in sys.argv:
    print('ECARTS'); [print(' ', *e) for e in ec]; print('DESACCORDS'); [print(' ', *d) for d in dis]
