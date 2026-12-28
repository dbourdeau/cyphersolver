"""98v.10: how unusual is the overlap with Ibn Nubata's epigram (Diwan, V01P1143: lee tuluha wa-'arduha ... idh lam ardaha /
fa-'jab laha 'atiqatan dabbartu minha ba'daha)?  Every window of 3 consecutive verses in the poetry corpus and in the Mamluk diwans
is scored by the number of the decrypt's words it contains. The words are those of the 15 undisputed signs only
(S15 and S17 words left out). Control: the same count for the rival decrypts of real_out.txt."""
import sys, re, glob, collections
sys.path.insert(0, '.')
from lang import lm
n = lambda t: lm.norm(t, 'arabic28').split()
V = [n(l) for l in open('lang/corpora/ar-classical-poetry.txt', encoding='utf8')]
src = ['poetry'] * len(V)
for f in sorted(glob.glob('lang/corpora/ar-[is]*diwan.txt')):
    t = re.sub(r'\n~~', ' ', open(f, encoding='utf8').read())
    for l in re.split(r'% %\s+\d*\s*\n?# %|\n#', t):
        w = n(re.sub(r'PageV\w+|ms\d+', ' ', l))
        if 3 <= len(w) <= 20: V.append(w); src.append(f[-22:-4])
print('verses', len(V))
df = collections.Counter(w for v in V for w in set(v))
def test(words, name):
    S = set(words); best = []
    for i in range(len(V) - 2):
        have = S & set(V[i] + V[i+1] + V[i+2])
        if len(have) >= 3: best.append((len(have), src[i], i, ' '.join(sorted(have)), ' / '.join(' '.join(v) for v in V[i:i+3])))
    c = collections.Counter(b[0] for b in best); best.sort(reverse=True)
    print('\n##', name, 'different words', len(S), 'windows by number shared', sorted(c.items(), reverse=True))
    for b in best[:6]: print('  ', b)
D = 'لي فروه لم ارضها طولا جعلت عرضها عتيقه فاعجب'.split()
print({w: df[w] for w in D})
test([w for w in D if w not in ('لي', 'لم')], 'decrypt, undisputed words')
for l in open('targets/ljs51corpus/solve_98v/real_out.txt', encoding='utf8').read().split('by word model')[0].splitlines()[2:12]:
    w = l.split()[2:]; w = [x for i, x in enumerate(w) if i not in (8, 10) and len(x) > 2]
    if len(set(w) & set(D)) <= 2: test(w, 'rival: ' + ' '.join(w))
