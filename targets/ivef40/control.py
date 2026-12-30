"""How often does a Ge'ez word give another known word when read backwards? Running words sampled from the texts of the Beta masaheft
data (GitHub, BetaMasaheft/Manuscripts, as a .tgz). Known = seen 3 times or more. Palindromes are not counted as hits.
Usage: python control.py <tarball>"""
import tarfile, re, sys, collections, random
C = collections.Counter(); T = tarfile.open(sys.argv[1])
for m in T:
    if m.name.endswith('.xml'):
        x = re.sub(r'<[^>]+>', '', T.extractfile(m).read().decode('utf8', 'replace'))
        C.update(re.findall(r'[\u1200-\u135a]+', x))
random.seed(1); known = {w for w, n in C.items() if n >= 3}
for lo, name in ((2, 'two signs or more'), (3, 'three signs or more')):
    W = [w for w in C if len(w) >= lo]; S = random.choices(W, [C[w] for w in W], k=20000)
    print(f'{name}: {100 * sum(w != w[::-1] and w[::-1] in known for w in S) / len(S):.1f}% of 20,000 running words')
