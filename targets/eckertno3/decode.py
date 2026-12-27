"""Look up the ledger words of the 106 telegrams in work/key.tsv and count.

    python decode.py            writes work/decoded_*.txt and work/counts.tsv
    python decode.py --check    makes them again in memory and compares (exit 1 if a file differs)

<...> = value from the key; +s, +ed = ending the clerk added. A few ordinary words that are also code words
are replaced too; the readings put them right. Python standard library only."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
p = lambda *a: os.path.join(H, 'work', *a)
KEY = {r['code word'].lower(): r['meaning'] for r in csv.DictReader(open(p('key.tsv'), encoding='utf-8'), delimiter='\t')}
LIST = {r['no']: r for r in csv.DictReader(open(p('telegram_list.tsv'), encoding='utf-8'), delimiter='\t')}
END = ('ting', 'ing', 'es', 'ed', 'er', 'ly', 's', 'd')


def look(w):
    w = w.lower()
    if w in KEY:
        return KEY[w], ''
    for e in END:
        if w.endswith(e):
            for s in (w[:-len(e)], w[:-len(e)] + 'e'):
                if len(s) > 2 and s in KEY:
                    return KEY[s], '+' + e
    return None


def build():
    out, rows, tot = {}, [], {}
    for g in ('unprinted', 'printed'):
        L = []
        for l in open(p(f'ledger_{g}.txt'), encoding='utf-8'):
            l = l.rstrip('\n')
            if not l or l.startswith('#'):
                L.append(l); no = l[1:5] if l.startswith('#N') else None; continue
            n = 0; o = []
            for t in re.findall(r"[A-Za-z]+|[^A-Za-z]+", l):
                v = look(t) if t.isalpha() else None
                if v:
                    n += 1; o.append(f'<{v[0]}{v[1]}>')
                else:
                    o.append(t)
            L.append(''.join(o))
            r = LIST[no]; u, c = int(r['unread words']), int(r['words from context only'])
            rows.append((no, g, n + u, n - c, u, c))
        out[p(f'decoded_{g}.txt')] = '\n'.join(L) + '\n'
        S = [r for r in rows if r[1] == g]
        rows.append(('sum', g) + tuple(sum(r[i] for r in S) for i in range(2, 6)))
    S = [r for r in rows if r[0] == 'sum']; rows.append(('sum', 'all') + tuple(sum(r[i] for r in S) for i in range(2, 6)))
    out[p('counts.tsv')] = 'telegram\tgroup\tcode_words\tread_with_key\tunread\tfrom_sense_only\tshare\n' + ''.join(
        '\t'.join(map(str, r)) + f'\t{r[3] / r[2]:.3f}\n' for r in rows)
    return out


if __name__ == '__main__':
    bad = 0
    for f, t in build().items():
        if '--check' in sys.argv:
            ok = os.path.exists(f) and open(f, encoding='utf-8').read() == t; bad += not ok
            print('ok ' if ok else 'DIFFERS', os.path.basename(f))
        else:
            open(f, 'w', encoding='utf-8', newline='\n').write(t)
    print(open(p('counts.tsv'), encoding='utf-8').read().splitlines()[-1]); sys.exit(bool(bad))
