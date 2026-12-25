"""Arabe 2703 ff. 5r-5v: do the four lines written under the names of the Qummi, Fahlawi, Tini and Nabati pens carry the known
key verses of the letter-swap ciphers? Two independent letter readings of each line are aligned with each verse and with 1,000
shuffles of it. Stdlib only, about 10 s. Letters: H h. / x kh / V dh / C sh / S D X Z emphatics / E ayn / G gh / L lam-alif; '.' unread."""
import random
SHAPE = dict(b=1, n=1, y=1, t=1, T=1, j=2, H=2, x=2, d=3, V=3, r=4, z=4, s=5, C=5, S=6, D=6, X=7, Z=7, E=8, G=8, f=9, q=9)
R1 = dict(Qummi='k m a w H X S l a h . d a r w s E x f y y d t w . a w r n x s C r T H l . X n x S T H s',
 Fahlawi='q d j D j z H z E w C k a . a T h . f w T h d m s j H X t x s b X S E H n a y l a x X r',
 Tini='X Z r q f t C T s h w s w s l h X l d l d a j x r a E E d b b a x l a H d a T t y k n a k S h S H G D D',
 Nabati='q d q x s C n y y d w d w S T t E r h . l a x X X j m h S X x H X a r S j a a H s k k a s t a t z f w')
R2 = dict(Qummi='k h a X w d H X . m L a h k r a r w l E s n H m y k t d w t a w r n r H C r w T H l H X n . x T H H s',
 Fahlawi='f q d j . j z H E r r w C k k L C h k w T h d m j s s H X b X t x S S E l E H n a r y L x X r',
 Tini='r X r X q t f C h C w s w s l X h l d l d H x r a E E d b . a x L H d r H a t T y k n a . k . h . S H S G n',
 Nabati='q d q x s C . y y r d w d w T H t E h r k L X H X H m h . X H x X a r S S j a a H s k k s a t l t z f w')
VERSE = {'Qummi verse (Miftah; Qalqashandi)': 'k m a w H X S l a l h d r s E f y b z x C G D T j t V n q',
 'Fahlawi verse (Miftah; Ibn Adlan)': 'q d D j z H r w C k a b T h m V s x X t G S n E l y l a f Z',
 'third verse, no pen named (Miftah)': 'X r q t C m w s f Z l V a j z E x b l a H d y T k n S h G D'}
def sc(a, b): return 2 if a == b else 1 if SHAPE.get(a, a) == SHAPE.get(b, b + '?') else -1
def nw(s, t):
    p = [-j * .5 for j in range(len(t) + 1)]
    for i, a in enumerate(s, 1):
        c = [-i * .5]
        for j, b in enumerate(t, 1): c.append(max(p[j - 1] + (-1 if a == '.' else sc(a, b)), p[j] - .5, c[-1] - .5))
        p = c
    return p[-1]
random.seed(2)
for name, rd in (('reader 1', R1), ('reader 2, blind', R2)):
    for line, s in rd.items():
        for v, t in VERSE.items():
            t = t.split(); r = nw(s.split(), t); u = t[:]; c = []
            for _ in range(1000): random.shuffle(u); c.append(nw(s.split(), u))
            m = sum(c) / 1000; sd = (sum((x - m) ** 2 for x in c) / 1000) ** .5
            print(f'{name:16}{line:9}{v:36} score {r:5.1f}  best of 1000 shuffles {max(c):5.1f}  z {(r - m) / sd:5.1f}')
