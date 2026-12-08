"""Decipher w791 (SBi, transposition key of 26 July 1918) from transcription.txt.

Prints to stdout only; writes nothing. Usage: python decode.py [--groups]
  --groups  print the untransposed code groups only, one part per line
Key and emendations: key.txt. Values: sbi_groups.tsv (Lasry's SBi decode).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = [3, 12, 7, 17, 21, 15, 2, 9, 14, 19, 0, 4, 20, 13, 8, 1, 11, 18, 10, 5, 16, 6]
SIZES = [39, 30, 37, 31, 33]          # groups per part as transcribed (part 3 is one short)
EMEND = {85: '57756', 99: '21080', 100: '80388', 125: '51432',
         156: '22632', 165: '67030', 169: '71612'}   # 1-based token number in w791 -> reading
RESTORE_P3 = '44103'                  # 38th group of part 3, missing on the document


def groups():
    lines, on = [], False
    for ln in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if ln.startswith('@w791'):
            on = True
            continue
        if on:
            if not ln.strip() or ln.startswith(('@', '#')):
                break
            lines += ln.split()
    return [g.rstrip('?') for g in lines]


def untrans(gs, order=ORDER):
    s = ''.join(gs)
    n = len(order)
    rows = -(-len(s) // n)
    full = len(s) % n or n
    cols, p = {}, 0
    for c in order:
        ln = rows if c < full else rows - 1
        cols[c] = s[p:p + ln]
        p += ln
    out = ''.join(cols[c][r] for r in range(rows) for c in range(n) if r < len(cols[c]))
    return [out[i:i + 5] for i in range(0, len(out), 5)]


def parts():
    w = [EMEND.get(i + 1, g) for i, g in enumerate(groups())]
    out, i = [], 0
    for k, n in enumerate(SIZES, 1):
        part = w[i:i + n]
        i += n
        if k == 3:
            part = part + [RESTORE_P3]
        out.append(untrans(part))
    return out


def values():
    v = {}
    for ln in open(os.path.join(HERE, 'sbi_groups.tsv'), encoding='utf-8'):
        if ln.startswith('#') or not ln.strip():
            continue
        f = ln.rstrip('\n').split('\t')
        v[f[2]] = (f[3], f[4])
    return v


def main():
    ps = parts()
    if '--groups' in sys.argv:
        for p in ps:
            print(' '.join(p))
        return
    v = values()
    for k, p in enumerate(ps, 1):
        print(f'== Teil {k} ({len(p)} groups)')
        for g in p:
            pl, val = v.get(g, ('', '[...]'))
            print(f'{g}\t{pl}\t{val}')
    print('== clear: nr 34298 p roem 4 Ludendorff')


if __name__ == '__main__':
    main()
