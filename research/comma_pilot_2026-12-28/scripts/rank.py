"""Filter and rank odd_lines.tsv / odd_runs.tsv: drop capitals, Roman numerals, minim blur and noisy surroundings; put lines rich in the letters
that vowel ciphers leave behind (b f k p x h y z) first. usage: python -X utf8 rank.py odd_lines.tsv docs.tsv out.tsv [per_book_max]"""
import sys, re, unicodedata, collections
RARE = set('bfkpxhyz')


def feats(t):
    L = [c for c in unicodedata.normalize('NFD', t) if c.isalpha() and c.isascii()]
    n = max(len(L), 1); l = [c.lower() for c in L]
    return (sum(c.isupper() for c in L) / n, sum(c in 'ixuvclmd' for c in l) / n, sum(c in 'iumntl' for c in l) / n,
            sum(c in RARE for c in l) / n, sum(c in 'aeiouv' for c in l) / n, len(set(l)), len(L), sum(c.isdigit() for c in t) / max(len(t), 1))


def keep(z, near, t):
    cap, rom, mini, rare, vow, div, n, dig = feats(t)
    return z >= 5 and near < 1 and cap < .35 and rom < .7 and mini < .6 and div >= 8 and rare >= .17 and dig < .15


if __name__ == '__main__':
    docs = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf8')}
    R = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf8')]; K = []
    for r in R:
        if keep(float(r[4]), float(r[6]), r[11]):
            f = feats(r[11]); K.append((float(r[4]) * (f[3] + .1) * min(f[6], 40) ** .5, r, f))
    per = collections.Counter(r[0] for _, r, _ in K); mx = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
    K = sorted((k for k in K if per[k[1][0]] <= mx), key=lambda k: -k[0])
    with open(sys.argv[3], 'w', encoding='utf8') as f:
        for s, r, ft in K:
            d = docs[r[0]]; f.write('\t'.join([f'{s:.1f}', d[2], d[3], d[5], str(per[r[0]]), r[1], r[2], r[3], r[4], r[6], f'{ft[3]:.2f}', f'{ft[4]:.2f}', r[11], r[0], d[9]]) + '\n')
    print(len(R), 'odd', len(K), 'kept, in', len({k[1][0] for k in K}), 'books')
