"""python make_key.py: rebuild key.tsv from the clerk's letters on 32551-210 alone, and test it on 32551-209 -> key.tsv, printed test."""
import collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
A = 'a b c ch d e f g h i j k l m n ñ o p q r rr s t u v w x y z'.split()   # 29 places; ch, rr and w are not used on 32551-210


def signs():
    for l in (HERE / 'transcription_32551-210_209.txt').read_text(encoding='utf-8').splitlines():
        if l[0] != '#':
            sheet, p, n, t = [x.strip() for x in l.split('|')]
            assert len(n.split()) == len(t), l
            for i, (a, b) in enumerate(zip(n.split(), t)): yield sheet, (int(p) - 1 + i) % 5, int(a), b


if __name__ == '__main__':
    c = collections.Counter(); hit = collections.Counter(); n = collections.Counter()
    for s, k, a, b in signs():
        v = (a - 11 - k) % 87; n[s] += 1; hit[s] += A[v % 29] == b
        if s == '210' and A[v % 29] == b: c[v] += 1
    rows = ['place\tletter\tbase1\tseen1\tbase2\tseen2\tbase3\tseen3']
    for i, a in enumerate(A):
        r = [str(i + 1), a]
        for j in range(3):
            v = i + 29 * j; r += [str(v + 11 if v < 86 else v - 76), str(c[v])]
        rows.append('\t'.join(r))
    (HERE / 'key.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('key.tsv: 32551-210 agrees with the clerk in %d of %d; test on 32551-209: %d of %d' % (hit['210'], n['210'], hit['209'], n['209']))
