"""Compare the blind transcription of the archival key (table_blind.tsv, lists_blind.tsv) with the key recovered from
the letters (../key.tsv), and give every nomenclator number of the target its entry on the sheet.
usage (from this folder): python3 -I -B compare.py > COMPARISON.txt      No language model, nothing fitted."""
import collections, hashlib, itertools, re

ALPH = 'abcdefghiklmnopqrstuxyz'
for line in open('FROZEN.sha256'):
    h, f = line.split()
    assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == h, f
print('frozen files: SHA-256 match\n')

# recovered key: read from key.tsv, not retyped
rank, openers = {}, {}
for line in open('../key.tsv', encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if p[0] != 'G':
        continue
    if p[1].startswith('opener'):
        for o in p[1].split()[1:]:
            openers[int(o)] = int(p[2].split('=')[1])
    else:
        rank[p[2]] = int(p[1])
assert ''.join(sorted(rank, key=rank.get)) == ALPH

rows = [l.rstrip('\n').split('\t') for l in open('table_blind.tsv', encoding='utf-8')]
letters = [c.lower() for c in rows[0][4:]]
print('letters on the sheet: %d, same letters and order as key.tsv: %s' % (len(letters), ''.join(letters) == ALPH))
ok = n = iok = 0
sheet_idx = []
for r in rows[1:]:
    idx = [int(x) for x in r[:3]]
    sheet_idx += idx
    ks = {openers.get(i) for i in idx}
    iok += sum(i in openers for i in idx) if len(ks) == 1 else 0
    k = ks.pop()
    good = 0
    for a, v in zip(letters, r[4:]):
        n += 1
        if (rank[a] - 1 + k) % 23 + 1 == int(v):
            good += 1
        else:
            print('  DIFFERENCE row', idx, a, 'sheet', v)
    ok += good
    print('row %s: k = %d, %d of %d cells agree' % (idx, k, good, len(letters)))
print('cells: %d of %d agree; index numbers: %d of %d in the right row' % (ok, n, iok, len(sheet_idx)))
print('openers in key.tsv that are not index numbers on the sheet:', sorted(set(openers) - set(sheet_idx)))
hist = collections.Counter()
for t in itertools.product(range(23), repeat=3):
    hist[sum(23 for a, r in zip(t, rows[1:]) if (int(r[4]) - 1 - a) % 23 == 0)] += 1
print('chance: the cells are not independent (each row is one cyclic shift). Over all %d triples of shifts: %s; mean %.1f of 69'
      % (23 ** 3, ', '.join('%d agree: %d' % (k, hist[k]) for k in sorted(hist, reverse=True)),
         sum(k * v for k, v in hist.items()) / 23 ** 3))

# openers and codes used
sheet = {}
for l in open('lists_blind.tsv', encoding='utf-8').read().splitlines()[1:]:
    im, num, text, struck, conf = l.split('\t')[:5]
    m = re.match(r'(\d+)', num)
    if m and text:
        sheet.setdefault(int(m.group(1)), []).append((text, struck, conf))
used, codes, carry = collections.Counter(), collections.Counter(), False
for l in open('../transcription.txt', encoding='utf-8'):
    if l.startswith('#'):
        continue
    for t in re.sub(r'\[[^\]]*\]', ' ', l).split():
        if re.fullmatch(r'C\d+', t):
            codes[int(t[1:])] += 1
            continue
        nums = [int(x) for x in t.strip('!=').split('.') if x.isdigit()]
        if nums and not carry:
            used[nums[0]] += 1
        carry = t.endswith('=')
print('\nopeners used in the ten letters:', dict(sorted(used.items())))
print('all of them index numbers on the sheet:', set(used) <= set(sheet_idx))
p115 = collections.Counter()
for l in open('../register_p115/transcription_vibe.txt', encoding='utf-8'):
    if not l.startswith('#'):
        p115.update(int(x) for x in re.findall(r'\b\d{3}\b', re.sub(r'\{[^}]*\}', ' ', l)))


def table(name, c):
    print('\n%s: %d numbers, %d tokens' % (name, len(c), sum(c.values())))
    for k in sorted(c):
        print('  %d\t%dx\t%s' % (k, c[k], ' / '.join('%s (%s)' % (t, cf) for t, s, cf in sheet.get(k, [('NOT ON THE SHEET', '', '-')]))))
    print('  with an entry: %d of %d numbers' % (sum(k in sheet for k in c), len(c)))


table('codes of the ten letters', codes)
table('codes of register p. 115', p115)
