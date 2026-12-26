"""Build the key from telegrams whose clear text survives from the time. The telegrams read here for the first time are not used.

    python derive_key.py           writes the key file(s)
    python derive_key.py --check   makes them again and compares

A word whose numbers match its letters one for one gives one vote for each letter. A number gets the letter with more than
half of its votes, if at least two of them agree; otherwise "?". A number that stands for a whole word is marked *word* in the table."""
import collections, pathlib, sys, unicodedata
import decode
H = pathlib.Path(__file__).resolve().parent
FILES = {'key_telegram_garcia.tsv': ('key_garcia.tsv', ('91\tz\t1\t\ttargets/garciaguerra1871 (ciphertext-only key of Brice Dudout), Zacatecas in the telegram of 6 June 1871; not from a clear text of the time',))}  # table of key telegrams: key file


def letters(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '1')) if c.isalpha() or c == '1').replace('1', 'ñ')


def votes(rows):
    V, codes = collections.defaultdict(collections.Counter), {}
    for r in rows:
        n, w = r['cipher'].split(), r['clear text']
        if w[0] == '*': codes[n[0]] = letters(w); continue
        if len(n) == len(letters(w)):
            for a, b in zip(n, letters(w)): V[a][b] += 1
    return V, codes


def build(rows):
    V, codes = votes(rows); K = {}
    for n, c in V.items():
        v, k = c.most_common(1)[0]
        K[n] = v if k >= 2 and 2 * k > sum(c.values()) else '?'
    return {**K, **codes}, V


def table(rows, extra=()):
    K, V = build(rows); out = ['cipher\tplain\tvotes for\tvotes against\tsource']
    for n in sorted(K, key=int):
        c = V.get(n)
        out.append(f"{n}\t{K[n]}\t" + (f"{c[K[n]] if K[n] != '?' else 0}\t{'; '.join(f'{b} {k}' for b, k in sorted(c.items()) if b != K[n])}\tletters" if c else '1\t\twhole word'))
    return '\n'.join(out + list(extra)) + '\n'


if __name__ == '__main__':
    for src, (dst, extra) in FILES.items():
        t = table(decode.rows(src), extra)
        if '--check' in sys.argv: assert decode.text(dst) == t, dst; print(dst, 'agrees with', src)
        else: open(H / dst, 'w', encoding='utf-8', newline='\n').write(t)
