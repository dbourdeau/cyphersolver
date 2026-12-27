#!/usr/bin/env python3
"""Chinese legations' secret code B, 1901: decode the 13 telegrams with key.tsv and compare with decryption.txt.

  python decode.py --counts          count the classes of classes.txt (no other file needed)
  python decode.py units.json        decode the groups and compare

units.json holds George Lasry's transcriptions, cut into groups of four figures. It is not in this folder: the
transcriptions are on his site, https://www.ww1ciphers.com/code/chinese-secret-code-b, and the cut file is posted
in issue #3885 of this repository.
"""
import hashlib, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SHA = '170deb9c5705581a72e25ad95bc2b5f6a20ba5ef93fc7c7a4d40f5961a8a5d9b'


def blocks(name):
    out, cur = {}, None
    for line in (HERE / name).read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            cur = line[3:]; out[cur] = ''
        elif cur and not line.startswith('#'):
            out[cur] += line.strip()
    return out


def counts():
    total = dict.fromkeys('cpso', 0)
    print('telegram    groups context print slips open  read')
    for t, s in blocks('classes.txt').items():
        n = {c: s.count(c) for c in 'cpso'}
        for c in n: total[c] += n[c]
        print('%-11s %6d %7d %5d %5d %4d %5.1f%%' % (t, len(s), n['c'], n['p'], n['s'], n['o'], 100 * (n['c'] + n['p']) / len(s)))
    all_ = sum(total.values()); read = total['c'] + total['p']
    print('total       %6d %7d %5d %5d %4d %5.1f%%' % (all_, total['c'], total['p'], total['s'], total['o'], 100 * read / all_))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1:] in ([], ['--counts']):
        return counts()
    raw = pathlib.Path(sys.argv[1]).read_bytes()
    print('units.json is the file of issue #3885:', hashlib.sha256(raw).hexdigest() == SHA)
    units = json.loads(raw)
    # New cut at the end of image 117: one figure is missing on the wire. 9 is supplied (day word 徑, the 25th).
    end = ''.join(units['43-img117'][-3:])
    end = end[:3] + '9' + end[3:]
    units['43-img117'][-3:] = [end[0:4], end[4:8], end[8:12]]
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line[:4].isdigit():
            f = line.split('\t'); key[int(f[0])] = f[1]
    want = blocks('decryption.txt'); same = 0
    for t, text in want.items():
        got = ''.join(key.get(int(g), '\u25a1') if g.isdigit() else '\u25a1' for g in units[t])
        same += got == text
        if got != text: print('differs:', t)
    print('%d of %d telegrams as in decryption.txt' % (same, len(want)))


if __name__ == '__main__':
    main()
