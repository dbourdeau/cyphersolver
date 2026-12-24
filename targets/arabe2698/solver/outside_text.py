"""Leakage test (asked for by B. Dudout, PR 3504, 24 Dec 2026): the solver of domain.py with the clear pages of the treatise replaced by other Arabic texts,
and with the clear pages stripped of the set phrases that the message repeats. Also the blind phrases of blind_test.py, counted by signs that get the letter of key.tsv.
   python -X utf8 outside_text.py <folder with fut.txt Alif.txt Ba.txt Ya.txt HurufDawriyya.txt InshaDawair.txt>
Texts: Ibn Arabi, OpenITI 0638IbnCarabi (FutuhatMakkiyya.Shia004687Vols-ara1, Alif, Ba, Ya, HurufDawriyya, InshaDawair); not committed."""
import sys, re, random, os
import domain as d, blind_test as b
from concurrent.futures import ProcessPoolExecutor
K = {l.split('\t')[0]: l.split('\t')[1:3] for l in open('../key.tsv', encoding='utf8') if l[0] != '#' and l.strip()}
def norm(t):
    t = re.sub('[أإآٱ]', 'ا', t).replace('ؤ', 'و').replace('ئ', 'ي').replace('ى', 'ي').replace('ة', 'ه').replace('ء', '')
    return ''.join(c for c in t if c in d.ai)
def clean(f): return re.sub(r'\s+', ' ', re.sub(r'[^\u0621-\u064a]+', ' ', open(f, encoding='utf8').read().split('#META#Header#End#')[-1]))
WORDS = 'نار هوا وهوا ما وما تراب وتراب حرف الحرف الاحرف احرف طبايع اربع اربعة الاعوان العون القسم والقسم الاسم اسم الميزان واليوم والساعة والكوكب التركيب الطبيعي فاكتمه'.split()
def texts(D):
    n = sum(map(len, d.P)); F = clean(D + '/fut.txt'); T = {'clear pages of 2698': d.P}
    T['clear pages without the shared words'] = [''.join(norm(w) for w in l.split() if w not in WORDS) for l in open('../clear_pages.txt', encoding='utf8') if l.strip()]
    hits = [m.start() for m in re.finditer('حروف|الحرف', F)]                     # densest passages on letters, same length as the clear pages
    c = {}
    for h in hits: c[h // 6000] = c.get(h // 6000, 0) + 1
    top = sorted(c, key=lambda k: -c[k])
    for i in range(4): T[f'Ibn Arabi on letters, passage {i+1}'] = [norm(F[top[i]*6000:top[i]*6000+6000])[:n]]
    T['Ibn Arabi on letters, 40 passages'] = [norm(F[k*6000:k*6000+6000]) for k in top[:40]]
    T['Ibn Arabi, five short books on letters'] = [norm(clean(f'{D}/{f}.txt')) for f in 'Alif Ba Ya HurufDawriyya InshaDawair'.split()]
    r = random.Random(1)
    for i in range(3): p = r.randrange(len(F) - 9000); T[f'Ibn Arabi, random passage {i+1}'] = [norm(F[p:p+9000])[:n]]
    return T
def share(k, segs):
    s = [c for g in segs for c in g]; m = sum(k.get(c) == K[c][0] for c in s); return m, m + sum(k.get(c) in K[c][1].split() and k.get(c) != K[c][0] for c in s), len(s)
def job(a):
    name, pages, seed = a
    if name == 'blind':
        S = d.S0; arg = seed; fit = [g for i, g in enumerate(S) if (i % 2 == arg if arg < 2 else (i < 6) == (arg == 2))]; rest = [g for g in S if g not in fit]
        k = d.solve(fit, d.mix(d.P), R=30)[0][2]; return name, arg, 0, *share(k, rest), ''
    S = d.S0; lp = d.mix(pages)
    if seed >= 0:
        f = [c for g in S for c in g]; random.Random(seed).shuffle(f); S = d.cut(f)
    r = d.solve(S, lp, R=30)[0]; return name, seed, r[0], *share(r[2], d.S0), r[1]
if __name__ == '__main__':
    T = texts(sys.argv[1]); J = [('blind', None, i) for i in range(4)] + [(n, p, s) for n, p in T.items() for s in range(-1, 6)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(job, J))
    for r, n in zip(R, ('1,3,5,7,9,11', '2,4,6,8,10', '1-6', '7-11')): print(f'key fitted on phrases {n}: {r[3]} of {r[5]} unseen signs get the main letter of key.tsv ({r[3]/r[5]:.0%}), {r[4]} the main or a second letter')
    for n in T:
        v = [r for r in R if r[0] == n]; t = v[0]; print(f'{n} ({sum(map(len, T[n]))} letters) | score {t[2]:.2f}, best of 6 shuffles {max(r[2] for r in v[1:]):.2f} | {t[3]} of {t[5]} signs get the main letter\n    {t[6]}')
