"""Letter of 6 April 1668 counted with the note in the margin, as a blind reader copied it
(RULE.md, README.md, blind_reading.tsv). Run: python count_words.py  (writes words.tsv)"""
import csv, pathlib, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
H = pathlib.Path(__file__).resolve().parent
T = H.parent


def fold(s):
    """Case, accents, u/v, i/j/y and doubled letters."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', s)


def dist(a, b):
    """Letters to put in, leave out or change."""
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


def bar(n):
    """Words needed: 95 %, or at most 2 holes under 40 words."""
    need = -(-95 * n // 100)
    return min(need, n - 2) if n < 40 else need


CODES = {   # word code -> (note in copy A, note in copy B, left out by the plan of 26 December)
    'w01': ('Heer', 'Heer', True), 'w05': ('de koning', 'de koning', False), 'w09': ('sijn Ed', 'sijn Ed', False),
    'w10': ('resolute(lijck)', 'resolute(lijck)', False), 'w12': ('hij', 'hij', False), 'w15': ('ordres', 'ordres', False),
    'w16': ('hij', 'hij', False), 'w18': ('daer', 'dat', False), 'w21': ('haer Ho: Mo:', 'haer Ho: Mo:', False),
    'w26': ('heer', 'den[?]', False), 'w28': ('van de', 'van de', False), 'w29': ('keijser', 'keijser', False),
    'w33': ('Spanjen', 'Spanjen', False)}
for i, name in enumerate(('margin0406_A.txt', 'margin0406_B.txt')):     # the words above stand in the copies, in this order
    t = (T / name).read_text(encoding='utf-8'); pos = 0
    for v in CODES.values():
        w = v[i].split('(')[0]; pos = t.index(w, pos) + len(w)
blind = list(csv.DictReader(open(H / 'blind_reading.tsv', encoding='utf-8'), delimiter='\t'))
plain = lambda x: x.split(' (')[0].replace('?', '')
words = [b for b in blind if b['place'] == 'control' and b['crop'].startswith('word')]
nums = [b for b in blind if b['place'] == 'control' and b['crop'].startswith('number')]
good = sum(dist(fold(plain(b['reader'])), fold(b['on_file'])) <= 1 for b in words)
goodn = sum(b['reader'] == b['on_file'] for b in nums)
assert len(words) == 13 and len(nums) == 4 and good >= 11 and goodn == 4, 'the reading is not valid'


def confirmed(w):
    """Every crop of this place read as on file, with no doubt mark."""
    bs = [b for b in blind if b['place'] == w]
    assert bs, w
    return all('?' not in b['reader'] and (b['reader'] == b['on_file'] if b['crop'].startswith('number')
               else fold(b['reader']) == fold(b['on_file'])) for b in bs)


rows = [l.split() for l in (T / 'decryption0406.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
n, key, clear, out = len(rows), 0, 0, []
assert n == 36 and {r[0] for r in rows if r[1][0] == '#'} == set(CODES)
for w, letters in rows:
    if w not in CODES: key += 1; out.append((w, letters, '', '', '', 'key')); continue
    a, b, left = CODES[w]
    st = 'hole' if not confirmed(w) else 'left out' if left else 'clear'
    clear += st == 'clear'
    out.append((w, letters, a, b, ' + '.join(x['reader'] for x in blind if x['place'] == w), st))
with open(H / 'words.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('word\tkey_output\tmargin_copy_A\tmargin_copy_B\tblind_reader\tstate\n' + ''.join('\t'.join(r) + '\n' for r in out))
low, first = key + clear, sum(r[5] == 'left out' for r in out)
print(f'blind reading: controls {good} of 13 words, {goodn} of 4 numbers')
print(f'6 April 1668: {n} words; numbers alone {key} ({key / n:.3f}); with the margin {low} ({low / n:.3f}), {low + first} with the first 914 ({(low + first) / n:.3f}); bar {bar(n)}')
print('open:', '; '.join(f'{r[0]} {r[1]}: {r[2]} / {r[4]} [{r[5]}]' for r in out if r[5] in ('hole', 'left out')))
