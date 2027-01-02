"""Key.tsv on transcription.txt: cut the letters into the words of reading_plain and count the words that come out exactly.
python3 decode.py --write   writes words.tsv and decryption.txt;   python3 decode.py --check   compares and prints the count"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = ('two of these five being slaves will be recommended to mercy stop court will assemble again to consider recommendations '
        'in cases of five not sentenced to death but will not recommend to mercy two sentenced to death stop the two sentenced '
        'to death were also charged with tugr murders').split()


def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


KEY = {r.split('\t')[0]: r.split('\t')[1] for r in rows('key.tsv')[1:]}


def letters():
    """list of the shapes each letter can have"""
    s = ''.join(l.split(' ', 1)[1] for l in rows('transcription.txt'))
    return [re.findall('[a-z]', m[0]) for m in re.finditer(r'\{[^}]*\}|[a-z]', s)]


def cut(C):
    """cut the letters into the words with the fewest differences (letter wrong, left out or extra = 1); at a tie, more exact words"""
    n = len(C)
    val = [{KEY[a] or '?' for a in c} for c in C]
    best = [{1: (0, None)}] + [{} for _ in TEXT]          # the first letter stands before the first word
    for k, w in enumerate(TEXT):
        for i, (cost, _) in best[k].items():
            row = {i: 0}
            for j in range(i, min(n, i + len(w) + 4)):
                row[j + 1] = row[j] + 1
            for ch in w:
                new = {i: row[i] + 1}
                for j in range(i, min(n, i + len(w) + 4)):
                    new[j + 1] = min(new[j] + 1, row[j + 1] + 1, row[j] + (ch not in val[j]))
                row = new
            for j, c in row.items():
                c += .01 * (c > 0)
                if cost + c < best[k + 1].get(j, (1e9,))[0]:
                    best[k + 1][j] = (cost + c, i)
    j = min(best[-1], key=lambda j: best[-1][j][0] + n - j)
    ends = [j]
    for k in range(len(TEXT), 0, -1):
        j = best[k][j][1]
        ends.append(j)
    return ends[::-1]


def table():
    C = letters()
    e = cut(C)
    out = []
    for w, i, j in zip(TEXT, e, e[1:]):
        c = C[i:j]
        ok = len(c) == len(w) and all(ch in {KEY[a] for a in x} for ch, x in zip(w, c))
        cipher = ''.join(x[0] if len(x) == 1 else '{' + '/'.join(x) + '}' for x in c)
        plain = ''.join(ch if ok else (next((KEY[a] for a in x if KEY[a]), '?')) for ch, x in zip(w if ok else c, c))
        out.append((cipher, plain, w, 'no' if not ok else 'doubtful letter' if any(len(x) > 1 for x in c) else 'exact'))
    return C, e, out


if __name__ == '__main__':
    C, e, T = table()
    lines = 'no\tcipher\tkey gives\treading\tstatus\n' + ''.join(f'{n}\t' + '\t'.join(r) + '\n' for n, r in enumerate(T, 1))
    dec = '# key.tsv on transcription.txt, cut into words. ? = letter without a value.\n? ' + ' '.join(r[1] for r in T) + ' ' + ''.join(KEY[c[0]] or '?' for c in C[e[-1]:]) + '\n'
    for name, t in (('words.tsv', lines), ('decryption.txt', dec)):
        p = os.path.join(HERE, name)
        if '--write' in sys.argv:
            open(p, 'w', encoding='utf-8').write(t)
        elif '--check' in sys.argv:
            assert open(p, encoding='utf-8').read() == t, name
    s = [r[3] for r in T]
    g = len(s) - s.count('no')
    print(f"{g} of {len(s)} words exact ({100 * g / len(s):.1f}%); {s.count('exact')} ({100 * s.count('exact') / len(s):.1f}%) without a doubtful letter; letters {len(C)}, before the text 1, after it {len(C) - e[-1]}")
