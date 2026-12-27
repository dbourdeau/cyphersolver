"""Apply key.tsv to the fee marks of marks.tsv. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, count, and compare the two phrases"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
key = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
FULL = {k[0]: k[1] for k in key}
SURE = {k[0]: k[1] for k in key if k[2] != 'probable'}
LOVETH = dict(SURE, d='3', l='4', v='5', e='6', t='7', h='8', s='0')       # GOD LOVETH US; v also for u = 9
rows = [l.split('\t') for l in (H / 'marks.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#'][1:]
ROMAN = {'j': 1, 'ij': 2, 'x': 10, 'xij': 12, 'xii': 12, 'xvi': 16, 'xviij': 18}
def pence(mark, K, plain=False):
    """sum in pence, or None if a sign has no value"""
    t = 0; found = re.findall(r'([A-Za-z0-9-]+)\^([sd])', re.sub(r'(debet|next und\^r|Relaxtur|deb\\b)', ' ', mark))
    for n, u in found:
        n = n.replace('-', '')
        if n.lower() in ROMAN: v = ROMAN[n.lower()]
        elif n.isdigit() and (plain or n in ('4', '10')): v = int(n)
        else:
            v = [K.get(c, '8' if c == '8' else None) for c in n.lower()]
            if None in v: return None
            v = int(''.join(v))
        t += v * (12 if u == 's' else 1)
    return t if found else None
def show(p): return '?' if p is None else ' '.join(x for x in (f'{p // 12}s' if p >= 12 else '', f'{p % 12}d' if p % 12 else '') if x) or '0d'
out, sums = [], collections.defaultdict(list)
for page, mark, kind, entry in rows:
    a = None if kind == 'open' else pence(mark, SURE, kind == 'plain')
    b = None if kind == 'open' else pence(mark, FULL, kind == 'plain')
    c = None if kind == 'open' else pence(mark, LOVETH, kind == 'plain')
    assert (a is not None) == (kind in ('sure', 'plain')), (page, mark, kind, a)
    sums[kind].append((mark, a, b, c)); out.append(f'{page}\t{mark}\t{kind}\t{show(a)}\t{show(b) if a is None else ""}')
text = '# page, mark, kind, sum by the sure letters, sum if the phrase GOD HELP US is right (probable only)\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
n = {k: len(v) for k, v in sums.items()}; L = len(rows) - n['plain']
print(len(rows), 'marks', n, f"| {n['sure']} of {L} marks with letters need only g, o, b, 6 ({n['sure'] / L:.1%})")
strict = sum(set(re.sub(r'\^r|\^[sd]|debet|deb|next und|Relaxtur|paup|nil|ceed|[^a-z0-9]', '', m.lower())) <= set('go') for m, *_ in sums['sure'])
print('of these with g and o alone:', strict)
plain = {a for _, a, _, _ in sums['plain']}
for name, i in (('GOD HELP US', 2), ('GOD LOVETH US', 3)):
    v = [x[i] for x in sums['phrase'] if x[i] is not None and x[i] < 24]
    print(f'{name}: {sum(x in plain for x in v)} of {len(v)} sums under 2s also stand in plain figures; sums of nought: {sum(x == 0 for x in v)}')
sys.exit(not same)
