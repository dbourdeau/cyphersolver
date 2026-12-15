"""Matched control: the same hill-climb, mono (bijective) and homophonic (26 symbols -> any letter),
on (a) English of the residue's length enciphered each way, (b) the letter's residue.
Usage: python targets/utah1858/control.py [restarts]"""
import sys, random, math, re
sys.path.insert(0, '.')
from lang import lm
exec(open('targets/utah1858/analyse.py', encoding='utf-8').read().split("from lang import lm")[0])
m = lm.load('en-modern'); A = 'abcdefghijklmnopqrstuvwxyz'
ENG = re.sub('[^a-z]', '', """My dear brother, I take my pen to write you a few lines to let you know that we are all well at present
and hope these lines will find you the same. The army came through the city on the twenty sixth of last month and
went on to the west side of the lake where they are building a camp. The people moved south in the spring and most
of them have now come back to their homes, and the crops look well though the grasshoppers have done some damage
in the north settlements. Times are hard and goods are very dear, flour is twelve dollars a hundred and there is
little money to be had. I have been working for the merchants who came in with the train and they pay me in goods.
Mother has been poorly this summer but is better now. We had a letter from cousin Thomas who is at Fort Bridger and he
says the soldiers are glad the trouble is over. There is much talk of what the governor will do and nobody knows how
long the troops will stay. Tell father that the cattle came through the winter in good order and that we have sold
the two oxen to the contractors for a fair price. I wish you would write as soon as you get this and tell me all the
news from home, for we hear very little here and the mail is slow. Give my love to all the family and to the
neighbours who ask after us. The weather has been very hot and dry and the creeks are low. The brethren are getting
in the harvest and the wheat is good this year. I must close for this time as the mail goes out in the morning and I
have some other letters to write. Remember me to uncle John and tell him I will answer his letter by the next mail.
Your affectionate brother until death. Write soon and do not forget to send the papers you promised me last fall.
We have had no news from the east since the express came in and we are anxious to hear how things stand there.""")[:len(res)]
EF = dict(zip(A, [8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,.15,.77,4.0,2.4,6.7,7.5,1.9,.1,6.0,6.3,9.1,2.8,1.0,2.4,.15,2.0,.07]))
EF = {k: v/sum(EF.values()) for k, v in EF.items()}
def S(t):
    n = len(t); c = collections.Counter(t)
    kl = sum((c[a]/n) * math.log((c[a]/n)/EF[a]) for a in c)
    return m.per_char(t) - 2.0*kl
def climb(ct, bij, restarts):
    syms = sorted(set(ct)); best = (-1e9, None)
    for r in range(restarts):
        k = {s: random.choice(A) for s in syms} if not bij else dict(zip(syms, random.sample(A, len(syms))))
        dec = lambda: ''.join(k[c] for c in ct); cur = S(dec()); T = 0.3
        for it in range(30000):
            s = random.choice(syms); old = k[s]
            if bij:
                t = random.choice(syms); k[s], k[t] = k[t], k[s]
            else: k[s] = random.choice(A)
            sc = S(dec())
            if sc > cur or random.random() < math.exp((sc-cur)/T): cur = sc
            else:
                if bij: k[s], k[t] = k[t], k[s]
                else: k[s] = old
            T = max(0.002, T*0.9997)
        if cur > best[0]: best = (cur, dec())
    return best
R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
random.seed(1858)
mono = dict(zip(A, random.sample(A, 26)))
ct_mono = ''.join(mono[c] for c in ENG)
# homophonic: 26 symbols spread over the commonest letters (e,t,a,o get 2-3), rare letters share nothing
hom = {}; pool = list(A); random.shuffle(pool); plan = 'eeettaaoonisrhldcumwfgypbv'
for sym, pl in zip(pool, plan): hom.setdefault(pl, []).append(sym)
ct_hom = ''.join(random.choice(hom.get(c, [mono[c]])) for c in ENG)
print('english plaintext score', round(m.per_char(ENG), 3), 'len', len(ENG), 'IC hom ct', round(ic(ct_hom), 4))
for name, ct, bij in [('control mono', ct_mono, True), ('control homophonic', ct_hom, False),
                      ('letter residue mono', res, True), ('letter residue homophonic', res, False)]:
    s, d = climb(ct, bij, R)
    ok = sum(a == b for a, b in zip(d, ENG)) / len(ENG) if 'control' in name else None
    print(f'{name}: best {s:.3f}', f'letters right {ok:.0%}' if ok is not None else '', '|', d[:120], flush=True)
