"""Values for codes that are missing from the frozen key, or whose frozen value is too long or wrong, taken from reading_v2.txt, i.e.
from the period gloss of the second copies. The frozen key (contributor_kvant/nyckel_full.tsv) is not changed.
Writes key_additions.tsv (code, frozen value, new value, words it is used in, words of these that the gloss confirms, confidence) and
words_v2.tsv (class of each word: frozen = the frozen key alone gives it; additions = with the new values; irregular = neither).
Confidence: high = at least two different words under the gloss need it, medium = one word, low = no gloss over it.
Fitted on these pages: the figures with additions are not a test of the key. Control: the additions are shuffled among their codes."""
import pathlib, sys, random
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
from score_blind import tr, val, key, fold
H = pathlib.Path(__file__).resolve().parent
ADD = dict(p.split('=') for p in """1010=p 1012=xi 1014=tt 1017=jo 1028=konungen 1050=qua 1075=rr 1077=slo 1084=ci 1085=il 1087=bri 1090=im 1093=nds 1097=or 1098=bre
1099=ly 1103=tro 1104=storviziren 1122=g 1124=f 1136=pra 1139=dre 1142=ex 1156=chu 1163=ur 1164=cu 1168=fro 1180=ck 1186=on 1195=said_effendi 1201=ur 1205=h
1207=pi 1222=gt 1240=å 1248=ss 1275=ca 1303=t 1321=do 1324=mi 1325=ng 1326=assoff 1338=ker 1356=cha 1361=o 1363=fra 1372=ju 1373=u 1375=ni 1376=ou 1400=x
1405=my 1411=ngen 1416=un 1429=as 1437=gi 1440=ia 1449=e 1478=is 1494=skri 1496=vo 1502=kt 1504=st 1512=go 1516=ki 1519=ski 1523=bu 1543=f 1545=us 1575=ir
1578=slu 1579=ion 1584=tractat 1586=commerce 1587=bry 1588=vi 1591=es 1612=ko 1615=ss 1616=rt 1619=m 1620=st 1622=fur 1646=fle 1656=fri 1662=got 1666=spo
1673=et 1674=tret 1675=am 1678=klo 1684=alliance 1695=sy 1697=ol 1702=able 1709=ade 1712=re 1731=aj 1739=ide 1747=ie 1160=en""".split())
k2 = {**key, **ADD}
def words(k, T):
    gv = [l.split('\t') for l in (H / 'gloss_compare.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    glossed = defaultdict(list)
    for p, _, _, gl, gs, _, _ in gv: glossed[p] += [gl != '-'] * len(gs.split())
    for l in (H / 'reading_v2.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#'): continue
        pg, *ws = l.split(); G = T[pg]; i = 0
        for w in ws:
            if w == '|': continue
            w, n = w.rsplit(':', 1); gs = G[i:i + int(n)]; ok = all(glossed[pg][i:i + int(n)]); i += int(n)
            yield pg, gs[0][0], w, gs, ''.join(val(g, k) for _, g in gs), ok
        assert i == len(G), pg
def cls(k, T):
    return [(p, ln, w, gs, ok, 'frozen' if fold(''.join(val(g) for _, g in gs)) == fold(w) else 'additions' if fold(d) == fold(w) else 'irregular', d) for p, ln, w, gs, d, ok in words(k, T)]
T = tr(); W = cls(k2, T); use = defaultdict(lambda: [set(), set()])
for p, ln, w, gs, ok, c, d in W:
    for _, g in gs:
        use[g[:4]][0].add(w.lower()); ok and use[g[:4]][1].add(w.lower())
o = ['code\tfrozen_value\tnew_value\twords\tgloss_confirmed\tconfidence']
for c in sorted(ADD):
    a, b = use[c]
    if not a: continue
    o.append('\t'.join([c, key.get(c, '-'), ADD[c], ' '.join(sorted(a)), str(len(b)), 'high' if len(b) > 1 else 'medium' if b else 'low']))
(H / 'key_additions.tsv').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
(H / 'words_v2.tsv').write_text('page\tline\tword\tgroups\twith_additions\tclass\n' + '\n'.join('\t'.join([p, ln, w, ' '.join(g for _, g in gs), d, c]) for p, ln, w, gs, ok, c, d in W) + '\n', encoding='utf-8', newline='\n')
for name, d in (('A', '1'), ('B', '3'), ('both', '13')):
    S = [x for x in W if x[0][0] in d]
    c = Counter(x[5] for x in S); n = len(S)
    print(name, n, 'words;', ', '.join(f'{k} {c[k]} ({100*c[k]/n:.1f}%)' for k in ('frozen', 'additions', 'irregular')))
new = [c for c in ADD if c in use]; conf = Counter(l.split('\t')[5] for l in o[1:])
print('values used:', len(new), '- not in the frozen key', sum(c not in key for c in new), ', changed', sum(c in key for c in new), '; confidence', dict(conf))
base = sum(x[5] == 'additions' for x in W); rnd = random.Random(1); best = []
for _ in range(200):
    v = [ADD[c] for c in new]; rnd.shuffle(v); best.append(sum(x[5] == 'additions' for x in cls({**key, **dict(zip(new, v))}, T)))
print(f'words gained by the additions {base}; the same values shuffled among their codes, 200 times: mean {sum(best)/200:.1f}, max {max(best)}')
print('irregular:', '; '.join(f'{x[0]} {x[1]} {x[2]}={x[6]} [{" ".join(g for _, g in x[3])}]' for x in W if x[5] == 'irregular'))
