"""Are the wrong letters Morse slips? A permutation test on the pairs (cipher letter wanted -> cipher letter written).
Python standard library only; a few seconds.

    python errors.py

It tests Morse only. It does not test slips of the pen or of reading a handwritten draft: for that we would need
the sender's hand, and any list of "easily confused" letters drawn up now would be drawn up after seeing the pairs.

The pairs are the single-letter changes in the mended words of both folders (this one and ../tolentino1875b), one per
changed letter, where the letter wanted has a value in the key. Left out: letters lost or added (the n lost in the
first Santiago, ramificación, ni for m in Yesca, u for su), and letters whose plain value has no cipher letter in the key
(v in evitar, b in pueblos, z in Fuerza, ñ in mañana, ll in llame, and the n/l exchange of mañana). The script checks each pair
against the word tables: the letter written must stand in the cipher word, and the letter wanted must be the key's
letter for a letter of the reading. The pairs with cipher x of the second key rest on mended words only (x = i is known
from them alone).

Distance between two letters = edit distance between their dot-dash strings. In American Morse the spaced letters
(c, o, r, y, z) are written with a space and the long dash of l as L: a crude measure. Two nulls:
1. the letter written replaced by a random cipher letter (other than the one wanted) drawn from the three telegrams;
2. the letters written shuffled among the pairs."""
import csv, pathlib, random, re, unicodedata
from collections import Counter
H = pathlib.Path(__file__).resolve().parent
B = H.parent / 'tolentino1875b'

AM = dict(a='.-', b='-...', c='.. .', d='-..', e='.', f='.-.', g='--.', h='....', i='..', j='-.-.', k='-.-', l='L', m='--',
          n='-.', o='. .', p='.....', q='..-.', r='. ..', s='...', t='-', u='..-', v='...-', w='.--', x='.-..', y='.. ..',
          z='... .')
IN = dict(a='.-', b='-...', c='-.-.', d='-..', e='.', f='..-.', g='--.', h='....', i='..', j='.---', k='-.-', l='.-..', m='--',
          n='-.', o='---', p='.--.', q='--.-', r='.-.', s='...', t='-', u='..-', v='...-', w='.--', x='-..-', y='-.--', z='--..')
AM['8'] = '-....'; IN['8'] = '---..'

# (folder, word as in the reading column of the word table, letter wanted, letter written)
PAIRS = [(H, 'Fuerza', 'k', '8'), (H, 'sierra', 'f', 't'), (H, 'Santiago', 'n', 'm'), (H, 'persiguen', 'f', 't'),
         (H, 'persiguen', 'n', 'u'), (H, 'Santiago', 'e', 'c'), (H, 'Santiago', 'f', 's'), (H, 'Santiago', 'b', 'd'),
         (H, 'tranquilidad', 'f', 'n'), (H, 'tranquilidad', 'r', 'c'), (H, 'tranquilidad', 'f', 't'),
         (H, 'tranquilidad', 'h', 'c'), (H, 'secciones', 'e', 'f'), (H, 'carta', 'd', 't'), (H, 'separación', 'a', 'e'),
         (H, 'accedía', 'f', 'k'), (H, 'accedía', 'l', 'a'), (H, 'pretención', 'a', 'l'), (H, 'pretención', 'b', 'd'),
         (H, 'a', 'l', 'a'), (H, 'esa', 'k', 'l'), (H, 'instancia', 'l', 'e'),
         (B, 'Parra', 'p', 'g'), (B, 'separación', 'x', 't'), (B, 'veintitrés', 'x', 'o'), (B, 'coronel', 'e', 'l')]


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z').replace('y', 'i')


def table(d, name): return list(csv.DictReader((d / name).read_text(encoding='utf-8').splitlines(), delimiter='\t'))


def units(s): return re.findall(r'll|[a-z0-9]', s.lower())


def check(d, word, want, wrote):
    inv = {r['plain']: r['cipher'] for r in table(d, 'key.tsv')}
    rows = [r for n in sorted(d.glob('words*.tsv')) for r in table(d, n.name) if r['status'] != 'read' and fold(r['reading']) == fold(word)]
    assert any(wrote in units(r['cipher']) for r in rows), (word, wrote)
    assert any(inv.get(p) == want for p in fold(word)), (word, want)


def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


for d, w, a, b in PAIRS: check(d, w, a, b)
P = [(a, b) for _, _, a, b in PAIRS]
C = [u for d in (H, B) for t in sorted(d.glob('transcription_0*.txt')) + sorted(d.glob('transcription.txt'))
     for u in re.findall(r'[a-z0-9]', re.sub(r'[{][^}]*[}]|#.*', '', t.read_text(encoding='utf-8').lower()))]
print(len(P), 'pairs; letters wanted most often:', Counter(a for a, _ in P).most_common(3))
for n, M in (('American', AM), ('International', IN)):
    o = sum(ed(M[a], M[b]) for a, b in P) / len(P); R = random.Random(1); N = []
    for _ in range(20000):
        s = 0
        for a, b in P:
            while True:
                c = R.choice(C)
                if c != a: break
            s += ed(M[a], M[c])
        N.append(s / len(P))
    print(f'{n} Morse: mean distance {o:.2f}; random letters written {sum(N) / len(N):.2f}, p = {sum(x <= o for x in N) / len(N):.3f}', end='; ')
    B2 = [b for _, b in P]; N = []
    for _ in range(20000):
        R.shuffle(B2); N.append(sum(ed(M[a], M[b]) for (a, _), b in zip(P, B2)) / len(P))
    print(f'written letters shuffled among the pairs {sum(N) / len(N):.2f}, p = {sum(x <= o for x in N) / len(N):.3f}')
