"""zhongxun1939: replay the cipher exercises of the 1939 training text (Chen Cheng papers 008-011001-00018-020).

    python decode.py          plants, controls and the replay; writes decryption.tsv
    python decode.py --pre    plants and controls only (run before the freeze)

All arithmetic is digit by digit without carry or borrow (加法逢十不進，減法借位不還). The plain code is the standard
Chinese telegraph code (targets/sunyatsen/tw.csv).
"""
import csv, os, random, re, sys

H = os.path.dirname(os.path.abspath(__file__))
TW = os.environ.get('SUNYATSEN_TW', os.path.join(H, '..', 'sunyatsen', 'tw.csv'))


def load():
    keys, ex, plain = {}, [], None
    for line in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        p = [x.strip() for x in line.split('|')]
        if line.startswith('PLAIN '):
            plain = (p[0].split()[1], p[1].split())
        elif line.startswith('KEY '):
            keys[p[0].split()[1]] = p[3:]
        elif line.startswith('EX '):
            ex.append({'n': p[0].split()[1], 'method': p[2].split()[1], 'dir': p[3].split()[1],
                       'groups': p[4].split()[1:], 'hand': p[5]})
    tw = {r['code']: r['character'] for r in csv.DictReader(open(TW, encoding='utf-8'))}
    k = {'M1': keys['M1'][0].split()[1], 'M2': keys['M2'][0].split()[1],
         'M3': ''.join(re.findall(r'\((\d{4})\)', keys['M3'][0])),
         'M4': [r.split()[1] for r in keys['M4']]}
    return k, ex, plain, tw


def add(a, b):
    return ''.join(str((int(x) + int(y)) % 10) for x, y in zip(a, b))


def sub(a, b):
    return ''.join(str((int(x) - int(y)) % 10) for x, y in zip(a, b))


def stream(key, n):
    return (key * (n // len(key) + 1))[:n]


def m1(digits, key, op):
    return op(digits, stream(key, len(digits)))


def m1alt(digits, key, enc=True):
    out, ks = [], stream(key, len(digits))
    for i in range(0, len(digits), len(key)):
        seg, kk = digits[i:i + len(key)], ks[i:i + len(key)]
        plus = (i // len(key)) % 2 == 0
        out.append((add if plus == enc else sub)(seg, kk))
    return ''.join(out)


def m2(groups, key, enc=True):
    out, prev = [], key
    for g in groups:
        if enc:
            out.append(add(g, prev)); prev = g
        else:
            p = sub(g, prev); out.append(p); prev = p
    return out


def m4(digits, rows, enc=True):
    out = []
    for i, d in enumerate(digits):
        row = rows[i % len(rows)]
        out.append(row[int(d)] if enc else str(row.index(d)))
    return ''.join(out)


def split4(s):
    return [s[i:i + 4] for i in range(0, len(s), 4)]


def run(k, ex, plain, tw):
    pchars, pcodes = plain
    res = []
    for e in ex:
        if e['method'] == 'M1' and e['dir'] == 'decrypt':
            got = split4(m1(''.join(e['groups']), k['M1'], sub))
        elif e['method'] == 'M2' and e['dir'] == 'decrypt':
            got = m2(e['groups'], k['M2'], enc=False)
        elif e['method'] == 'M1-alternating':
            got = split4(m1alt(''.join(pcodes), k['M1']))
        elif e['method'] == 'M4':
            got = split4(m4(''.join(pcodes), k['M4']))
        else:
            got = []
        if e['dir'] == 'decrypt':
            text = ''.join(tw.get(g, '□') for g in got)
            score = sum(a == b for a, b in zip(text, pchars))
            res.append((e, got, text, score, len(pchars)))
        else:
            ans = e['groups']
            # the student's 4A answer omits the first group: align it to the end of our output
            ours = got[-len(ans):]
            score = sum(a == b for a, b in zip(ours, ans))
            res.append((e, got, ' '.join(got), score, len(ans)))
    return res


def plants(k, tw):
    rnd = random.Random(1939)
    codes = sorted(tw)
    ok = n = 0
    for _ in range(300):
        p = [rnd.choice(codes) for _ in range(rnd.randint(3, 12))]
        d = ''.join(p)
        key5 = ''.join(rnd.choice('0123456789') for _ in range(5))
        key4 = ''.join(rnd.choice('0123456789') for _ in range(4))
        rows = [''.join(rnd.sample('0123456789', 10)) for _ in range(5)]
        n += 4
        ok += m1(m1(d, key5, add), key5, sub) == d
        ok += m1alt(m1alt(d, key5), key5, enc=False) == d
        ok += m2(m2(p, key4), key4, enc=False) == p
        ok += m4(m4(d, rows), rows, enc=False) == d
    return ok, n


def controls(k, ex, plain, tw):
    rnd = random.Random(1939)
    out = []
    for _ in range(1000):
        kk = dict(k)
        kk['M1'] = ''.join(rnd.choice('0123456789') for _ in range(5))
        kk['M2'] = ''.join(rnd.choice('0123456789') for _ in range(4))
        kk['M4'] = [''.join(rnd.sample('0123456789', 10)) for _ in range(5)]
        out.append(tuple(r[3] for r in run(kk, ex, plain, tw)))
    return out


def main():
    k, ex, plain, tw = load()
    ok, n = plants(k, tw)
    c = controls(k, ex, plain, tw)
    print(f'plants: {ok}/{n} round trips')
    for i, e in enumerate(ex):
        col = [x[i] for x in c]
        print(f'controls EX {e["n"]}: best {max(col)}, mean {sum(col) / len(col):.3f}')
    print(f'poem key codes as printed: {k["M3"]} -> ' + ''.join(tw.get(g, '□') for g in split4(k['M3'])))
    if '--pre' in sys.argv:
        return 0
    res = run(k, ex, plain, tw)
    with open(os.path.join(H, 'decryption.tsv'), 'w', encoding='utf-8') as f:
        f.write('exercise\tmethod\tdirection\ton_image\treplay\tmatched\tof\n')
        for e, got, text, score, total in res:
            f.write('\t'.join([e['n'], e['method'], e['dir'], ' '.join(e['groups']) + ' (' + e['hand'] + ')',
                               (' '.join(got) + ' = ' + text) if e['dir'] == 'decrypt' else text, str(score), str(total)]) + '\n')
            print(f'EX {e["n"]}: {score}/{total}  {text}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
