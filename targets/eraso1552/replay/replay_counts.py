"""Own replay (not the contributor's script) of Craig Vander Galien's sure-word list for the Eraso memorandum (issue #1386; word
list filed as contributor_cvg/counts/eraso1552.tsv from his repository at commit 1b3a6d7, 7 Dec 2026).

1. Tally of both columns (baseline_class = his first count, class = after his second pass), with and without the standalone comma
   (eraso_punctuation.tsv).
2. Each word row's cipher groups compared with the 'final' signs of the filed ledger contributor_cvg/documents/tokens_consensus.tsv
   over the row's span (page, line, position).
3. Each word counted sure decoded with his frozen key and compared with the printed word (letters only).
4. The holes listed by class, and the twenty promotions with the kind of evidence each cites (image re-reading or a value
   attested elsewhere).
It tests the word list against the ledger, key and reading, not the ledger against the images.
Run from the repository root: python -I targets/eraso1552/replay/replay_counts.py"""
import csv, json, re, collections, unicodedata

B = 'targets/eraso1552/contributor_cvg/'
k = json.load(open(B + 'key/key_frozen.json', encoding='utf-8'))
tab = {}
for sec in ('letters', 'doubles', 'syllables', 'nomenclator'):
    tab.update(k[sec])

led, order = {}, []
for r in csv.DictReader(open(B + 'documents/tokens_consensus.tsv', encoding='utf-8'), delimiter='\t'):
    a = (int(r['page']), int(r['line']), r['position'].strip())
    led[a] = r
    order.append(a)
idx = {a: i for i, a in enumerate(order)}

rows = list(csv.DictReader(open(B + 'counts/eraso1552.tsv', encoding='utf-8'), delimiter='\t'))
punct = list(csv.DictReader(open(B + 'counts/eraso_punctuation.tsv', encoding='utf-8'), delimiter='\t'))
for col in ('baseline_class', 'class'):
    for label, rs in (('cipher words', rows), ('with the comma', rows + punct)):
        c = collections.Counter(r[col] for r in rs)
        print('%-15s %-15s %d/%d = %.2f%%' % (col, label, c['sure'], len(rs), 100 * c['sure'] / len(rs)), dict(c))


def addr(s):
    m = re.match(r'p(\d+) L(\d+)\.(\+?\d+)', s.strip())
    return (int(m.group(1)), int(m.group(2)), m.group(3))


def norm(s):
    s = re.sub(r'\[=[^\]]*\]', '', s)
    s = unicodedata.normalize('NFD', s)
    return re.sub(r'[^a-z]', '', ''.join(ch for ch in s if not unicodedata.combining(ch)).lower())


span_bad, dec_bad, n_cmp = [], [], 0
for r in rows:
    sp = r['span']
    if '–' not in sp:
        continue
    try:
        a, b = (addr(x) for x in sp.split('–'))
    except AttributeError:
        span_bad.append((r['id'], 'span not parsed', sp))
        continue
    if a not in idx or b not in idx:
        span_bad.append((r['id'], 'address not in ledger', sp))
        continue
    seg = [led[order[i]] for i in range(idx[a], idx[b] + 1)]
    sig = [x for x in seg if x['kind'] not in ('clear', 'null', 'deleted', 'punctuation')]
    if ' '.join(x['final'] for x in sig) != r['cipher_groups'] and ' '.join(x['final'] for x in seg) != r['cipher_groups']:
        span_bad.append((r['id'], r['cipher_groups'], ' '.join(x['final'] for x in sig)))
    if r['class'] == 'sure' and '[' not in r['reading']:
        dec = ''.join(tab.get(x['final'], '?') for x in sig if x['kind'] == 'cipher')
        n_cmp += 1
        if norm(dec) != norm(r['reading']):
            dec_bad.append((r['id'], r['cipher_groups'], dec, r['reading']))
print('rows whose groups differ from the ledger over their span:', len(span_bad))
for x in span_bad[:12]:
    print('  ', x)
print('sure words compared with the key decode:', n_cmp, '| differing:', len(dec_bad))
for x in dec_bad[:40]:
    print('  ', x)
prom = [r for r in rows if r['baseline_class'] != 'sure' and r['class'] == 'sure']
kind = collections.Counter('image' if 'PARES' in r['evidence'] or 'crop' in r['evidence'] else 'attested value' for r in prom)
print('promotions:', len(prom), dict(kind))
holes = [r for r in rows if r['class'] != 'sure']
print('holes by class:', dict(collections.Counter(r['class'] for r in holes)))
print('holes by page:', dict(sorted(collections.Counter(r['span'][:3] for r in holes).items())))
