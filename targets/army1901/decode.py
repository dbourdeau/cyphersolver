"""Independent decoder for the 1901 General Staff outgoing grid table (catalogue 715).
Rebuilt here from the rule stated by Harumi-Matsuba (issue #374); it does not import the contributor's code.
Read-only: prints to stdout, writes nothing.  Usage: python decode.py [ct_outgoing1901.txt]
Count mode (1 Dec 2026): python decode.py --count [word_codes_2026-12-01.tsv]  (output in count_out.txt)"""
import re, sys, pathlib

K = {'': 'アイウエオ', 'k': 'カキクケコ', 'g': 'ガギグゲゴ', 's': 'サシスセソ', 'z': 'ザジズゼゾ', 't': 'タチツテト',
     'd': 'ダヂヅデド', 'n': 'ナニヌネノ', 'h': 'ハヒフヘホ', 'b': 'バビブベボ', 'p': 'パピプペポ', 'm': 'マミムメモ',
     'y': 'ヤ?ユ?ヨ', 'r': 'ラリルレロ'}
T = {}
for v in range(5):
    for u, c in zip('123456789', ['', 'k', 'g', 's', 'z', 't', 'd', 'n', 'h']):
        T['%d%s' % (v, u)] = K[c][v]
    T['%d0' % (v + 1)] = K['b'][v]          # b column: 10 20 30 40 50
    for u, c in zip('1234', 'pmyr'):
        T['%d%s' % (v + 5, u)] = K[c][v]
T['55'] = 'ワ'
T['65'] = 'ン'

# Issue #371: serial table of the incoming telegrams (00-67), tested here against the outgoing drafts.
ROWS = ['ア カ ガ サ ザ タ ダ ナ ハ バ パ マ ヤ ラ ワ', 'イ キ ギ シ ジ チ ニ ヒ ビ ピ ミ リ',
        'ウ ク グ ス ズ ツ ヌ フ ブ プ ム ユ ル', 'エ ケ ゲ セ ゼ テ デ ネ ヘ ベ ペ メ レ',
        'オ コ ゴ ソ ゾ ト ド ノ ホ ボ ポ モ ヨ ロ ン']  # 00-67, as in issue #371 / READING1901.en.md
INC = {}
for r in ROWS:
    for k in r.split():
        INC['%02d' % len(INC)] = k


def runs(line):
    out, cur = [], []
    for t in line.split():
        if re.fullmatch(r'\d+', t):
            cur.append(t)
        elif cur:
            out.append(''.join(cur))
            cur = []
    if cur:
        out.append(''.join(cur))
    return out


def dec(d, tab):
    return ''.join(tab.get(d[i:i + 2], '[%s]' % d[i:i + 2]) for i in range(0, len(d), 2))


# --- 1 Dec 2026: count mode (decision by Daniel Bourdeau, 1 Dec 2026) -------------------------------------------
# python decode.py --count [word_codes_2026-12-01.tsv]
# Applies the contributor's four re-read digits, leaves out the eight doubtful kana marked 〔 〕 in texts/*_reading.md,
# and counts an off-grid value as read only when the codes file marks it "accepted". Without the file: the 10 Nov count.
REREAD = {('3365241109422914215565936418496518', 6): '21', ('5584094427', 4): '21',      # blind reader agrees
          ('43962142220911840306', 1): '16', ('34110165986492', 4): '93'}               # not confirmed by him
DOUBT = {('02624148324221', 4), ('99506226522248', 1), ('99506226522248', 4), ('43962142220911840306', 1),
         ('34110165986492', 4), ('9216898048', 0), ('9216898048', 1), ('93212408840962657321', 6)}


def count(codes_file=None):
    codes = {}
    if codes_file:
        for row in pathlib.Path(codes_file).read_text(encoding='utf-8').splitlines():
            c = row.split('\t')
            if row.startswith('#') or len(c) < 3 or c[0] == 'value':
                continue
            if c[2] == 'accepted':
                codes[c[0]] = c[1].split()[0]
    doc, per, order = None, {}, []
    for line in pathlib.Path(__file__).with_name('ct_outgoing1901.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('C0'):
            doc = line.split()[0]
            per[doc] = [0, 0, 0]
            order.append(doc)
            continue
        if not line.strip() or line.startswith('#'):
            continue
        for d in runs(line):
            out = []
            for i in range(0, len(d), 2):
                k = REREAD.get((d, i // 2), d[i:i + 2])
                per[doc][0] += 1
                if k in T:
                    per[doc][1] += 1
                    ok = (d, i // 2) not in DOUBT
                    out.append(T[k] if ok else '〔%s〕' % T[k])
                elif k in codes:
                    ok = True
                    out.append('{%s}' % codes[k])
                else:
                    ok = False
                    out.append('[%s]' % k)
                per[doc][2] += ok
            print('  %s %-40s %s' % (doc, d, ''.join(out)))
    for x in order:
        print('%s pairs %d, in table %d, counted as read %d' % (x, *per[x]))
    tot = [sum(per[x][j] for x in order) for j in range(3)]
    print('total pairs %d, in table %d, counted as read %d (%.3f); codes file: %s' % (*tot, tot[2] / tot[0], codes_file))


if len(sys.argv) > 1 and sys.argv[1] == '--count':
    count(sys.argv[2] if len(sys.argv) > 2 else None)
    sys.exit(0)

f = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name('ct_outgoing1901.txt'))
tot = intab = inc = nruns = odd = 0
for line in f.read_text(encoding='utf-8').splitlines():
    if line.startswith('C0'):
        print(line)
        continue
    if not line.strip() or line.startswith('#'):
        continue
    for d in runs(line):
        nruns += 1
        odd += len(d) % 2
        p = [d[i:i + 2] for i in range(0, len(d), 2)]
        tot += len(p)
        intab += sum(x in T for x in p)
        inc += sum(x in INC for x in p)
        print('  %-40s %-22s | #371 table: %s' % (d, dec(d, T), dec(d, INC)))
print('runs %d (odd length %d), pairs %d, in grid table %d, inside #371 serial range %d' % (nruns, odd, tot, intab, inc))
