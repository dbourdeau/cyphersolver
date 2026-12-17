"""wangqinquan1933: replay the worked examples of Wang Qinquan's three wartime cipher methods (30 Nov 1933).

    python decode.py          plants, controls and the replay; writes decryption.tsv
    python decode.py --pre    plants and controls only (run before the freeze)

Each example's plain code is enciphered with the key written in the document and compared with the cipher written
beside it; the cipher is also deciphered back.
"""
import os, random, sys

H = os.path.dirname(os.path.abspath(__file__))
MODES = {'前': (0, 1), '後': (2, 3), '中': (1, 2), '端': (0, 3)}


def load():
    grid = sub = None
    adds, ex = {}, []
    for line in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        p = [x.strip() for x in line.split('|')]
        if line.startswith('GRID '):
            grid = (p[1].split()[1], p[2].split()[1])
        elif line.startswith('SUB '):
            sub = dict(zip(p[1].split()[1], p[2].split()[1]))
        elif line.startswith('ADD '):
            adds[p[0].split()[1]] = p[1]
        elif line.startswith('EX '):
            ex.append({'n': p[0].split()[1], 'key': p[2], 'plain': p[3].split()[1], 'cipher': p[4].split()[1]})
    return grid, sub, adds, ex


def grid_pair(pair, grid, inverse=False):
    left, top = grid
    if not inverse:
        return left[int(pair[0])] + top[int(pair[1])]
    return str(left.index(pair[0])) + str(top.index(pair[1]))


def grid_code(code, grid, mode, inverse=False):
    s = list(code)
    poss = [MODES['前'], MODES['後']] if mode == '全' else [MODES[mode]]
    for a, b in poss:
        s[a], s[b] = grid_pair(s[a] + s[b], grid, inverse)
    return ''.join(s)


def addsub(code, key, inverse=False):
    sign, digits = key[0], key[1:]
    plus = (sign == '+') != inverse
    return ''.join(str((int(c) + int(k)) % 10 if plus else (int(c) - int(k)) % 10) for c, k in zip(code, digits))


def encipher(e, grid, sub, adds, inverse=False):
    text = e['cipher'] if inverse else e['plain']
    if e['n'].startswith('G'):
        return grid_code(text, grid, e['key'][1], inverse)
    if e['n'].startswith('S'):
        m = {v: k for k, v in sub.items()} if inverse else sub
        return ''.join(m[c] for c in text)
    return addsub(text, adds[e['key']], inverse)


def score(grid, sub, adds, ex):
    return [encipher(e, grid, sub, adds) == e['cipher'] for e in ex]


def rand_key(rnd):
    grid = (''.join(rnd.sample('0123456789', 10)), ''.join(rnd.sample('0123456789', 10)))
    perm = rnd.sample('0123456789', 10)
    sub = dict(zip('1234567890', perm))
    adds = {k: rnd.choice('+-') + ''.join(rnd.choice('0123456789') for _ in range(4)) for k in ('捷密', '報密', '連密', '來密')}
    return grid, sub, adds


def plants(ex):
    rnd = random.Random(1933)
    ok = n = 0
    for _ in range(300):
        grid, sub, adds = rand_key(rnd)
        for e in ex:
            e2 = dict(e, plain=''.join(rnd.choice('0123456789') for _ in range(4)))
            e2['cipher'] = encipher(e2, grid, sub, adds)
            n += 1
            ok += encipher(e2, grid, sub, adds, inverse=True) == e2['plain']
    return ok, n


def main():
    grid, sub, adds, ex = load()
    ok, n = plants(ex)
    rnd = random.Random(1933)
    c = [sum(score(*rand_key(rnd), ex)) for _ in range(1000)]
    print(f'plants: {ok}/{n} round trips')
    print(f'controls: best {max(c)}/{len(ex)} examples exact, counts ' + str({k: c.count(k) for k in sorted(set(c))}))
    if '--pre' in sys.argv:
        return 0
    rows = []
    for e in ex:
        enc = encipher(e, grid, sub, adds)
        dec = encipher(e, grid, sub, adds, inverse=True)
        diff = sum(a != b for a, b in zip(enc, e['cipher']))
        rows.append((e, enc, dec, diff))
    with open(os.path.join(H, 'decryption.tsv'), 'w', encoding='utf-8') as f:
        f.write('example\tkey\tplain_on_image\tcipher_on_image\treplay_encipher\treplay_decipher\tdigits_differing\n')
        for e, enc, dec, diff in rows:
            f.write('\t'.join([e['n'], e['key'], e['plain'], e['cipher'], enc, dec, str(diff)]) + '\n')
            print(f'EX {e["n"]} {e["key"]}: {e["plain"]} -> {enc} (image {e["cipher"]}), back {dec}, differing digits {diff}')
    exact = sum(d == 0 for *_x, d in rows)
    print(f'real key: {exact}/{len(ex)} examples exact; digits {sum(4 - d for *_x, d in rows)}/{4 * len(ex)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
