"""Letters read with a key that had not seen them. Frozen keys: frozen/key_v5.tsv (without N° 5 and N° 11 of 1797),
frozen/key_v6.tsv (with N° 5, without N° 11), frozen/key_twelve.tsv (N° 2 to 12 of 1797, before any other letter was
worked). Right = the key value and the letters at that place in alignment.tsv are the same, or one is the beginning or the end
of the other (two letters or more). A word is right only if every sign of it is exactly right. Control: the values dealt out
again over the same signs, 1,000 times. N° 6, 8 and 9 of 1796 and N° 13 of 1797 stand apart: their clear copies had been in sight on a
contact sheet before the cipher was worked. So does N° 1 of 1796 (96N1), found last: once with key_twelve.tsv, once with
frozen/key_22.tsv, the table of the other 22 letters. Its two tables were run by script after the clear copy had been opened."""
import os, random, re
H = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: [l.rstrip('\n').split('\t') for l in open(os.path.join(H, f), encoding='utf-8')][1:]
val = lambda v: '' if v.startswith('(') else v
ok = lambda a, b: a == b or min(len(a), len(b)) > 1 and (a.startswith(b) or b.startswith(a) or a.endswith(b) or b.endswith(a))
norm = lambda w: re.sub('[^a-z0-9]', '', w.lower().replace('ij', 'y'))
random.seed(1)
tot = [0] * 5
for text, key in (('N5', 'key_v5.tsv'), ('N11', 'key_v6.tsv'), *((t, 'key_twelve.tsv') for t in ('96N2', '96N3', '96N4', '96N5', '96N7', 'N1', '96N6', '96N8', '96N9', 'N13', '96N1')), ('96N1', 'key_22.tsv')):
    K = {r[0]: val(r[1]) for r in rows('frozen/' + key)}
    A = [r for r in rows('alignment.tsv') if r[0] == text]
    S = [(r[2], r[3]) for r in A if r[2] in K]
    words = right = 0
    i = 0
    while i < len(A):                      # one cluster = the signs that share one entry in the last column
        j = i + 1
        while A[i][6] and j < len(A) and A[j][6] == A[i][6] and A[j][7] == A[i][7]: j += 1
        if A[i][6]:
            W = [norm(w) for w in A[i][6].split()]
            own = [k for k, w in enumerate(W) for _ in w]
            bad, pos = set(), 0
            for r in A[i:j]:
                if K.get(r[2]) != r[3]: bad |= set(own[pos:pos + len(r[3])])
                pos += len(r[3])
            words += len(W); right += len(W) - len(bad)
        i = j
    values, hits = list(K.values()), []
    for _ in range(1000):
        random.shuffle(values)
        R = dict(zip(K, values))
        hits.append(sum(ok(R[s], v) for s, v in S))
    n = sum(ok(K[s], v) for s, v in S)
    print(f'{text} ({key[4:-4]}): {len(A)} signs, {len(S)} with a value, {n} right; words {right} of {words}; shuffled keys: mean {sum(hits)/1000:.1f}, most {max(hits)}')
    if text in ('96N2', '96N3', '96N4', '96N5', '96N7', 'N1'):
        for k, x in enumerate((len(A), len(S), n, right, words)): tot[k] += x
print('six unseen letters (96N2-5, 96N7, N1): %d signs, %d with a value, %d right; words wholly right %d of %d (%.1f%%)' % (*tot, 100 * tot[3] / tot[4]))
