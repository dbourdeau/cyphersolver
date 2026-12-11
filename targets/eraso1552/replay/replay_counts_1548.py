"""Own replay (not the contributor's script) of Craig Vander Galien's sure-word list for Figueroa to Alba, Genoa, 20 Aug 1548
(issue #1386, word list filed as figueroa1548/counts/figueroa1548.tsv from his repository at commit 1b3a6d7, 7 Dec 2026).

1. Tally of the classes (sure / probable / restored / unresolved; every non-sure word is a hole).
2. Each word row's cipher groups compared with the signs of the filed ledger figueroa1548/tokens_final.tsv over the row's span
   (image.line.position), so the word list is tied to the ledger the reading was made from.
3. Each word counted sure decoded with his frozen key plus the 1548 overlay (targets/eraso1552/contributor_cvg/key/) and compared
   with the printed word (letters only, accents and editorial marks removed).
It tests the word list against the ledger, key and reading, not the ledger against the images.
Run from the repository root: python -I targets/eraso1552/replay/replay_counts_1548.py"""
import csv, json, re, collections, unicodedata

K = 'targets/eraso1552/contributor_cvg/key/'
k = json.load(open(K + 'key_frozen.json', encoding='utf-8'))
ov = json.load(open(K + '1548-final-changes.json', encoding='utf-8'))
tab = {}
for sec in ('letters', 'doubles', 'syllables', 'nomenclator'):
    tab.update(k[sec])
for sec in ov:
    if isinstance(ov[sec], dict):
        tab.update(ov[sec])

led = {}
order = []
for r in csv.DictReader(open('targets/eraso1552/figueroa1548/tokens_final.tsv', encoding='utf-8'), delimiter='\t'):
    a = (int(r['image']), int(r['cipher_line']), int(r['position']))
    led[a] = r
    order.append(a)
idx = {a: i for i, a in enumerate(order)}

rows = list(csv.DictReader(open('targets/eraso1552/figueroa1548/counts/figueroa1548.tsv', encoding='utf-8'), delimiter='\t'))
c = collections.Counter(r['class'] for r in rows)
print('words', len(rows), dict(c), 'sure share %.2f%%' % (100 * c['sure'] / len(rows)))


def addr(s):
    i, l, p = s.split('.')
    return (int(i), int(l), int(p))


def norm(s):
    s = re.sub(r'\[=[^\]]*\]', '', s)
    s = unicodedata.normalize('NFD', s)
    return re.sub(r'[^a-z]', '', ''.join(ch for ch in s if not unicodedata.combining(ch)).lower().replace('ñ', 'nn'))


span_bad = []
dec_bad = []
for r in rows:
    sp = r['span']
    if sp.startswith('before') or '–' not in sp:
        continue
    a, b = (addr(x) for x in sp.split('–'))
    if a not in idx or b not in idx:
        span_bad.append((r['id'], 'address not in ledger'))
        continue
    seg = [led[order[i]] for i in range(idx[a], idx[b] + 1) if led[order[i]]['kind'] in ('cipher', 'nomenclator', 'null', 'gap')]
    shapes = [x['shape'] for x in seg if x['kind'] != 'null']
    if ' '.join(shapes) != r['cipher_groups'] and ' '.join(x['shape'] for x in seg) != r['cipher_groups']:
        span_bad.append((r['id'], r['cipher_groups'], ' '.join(shapes)))
    if r['class'] == 'sure':
        dec = ''.join(tab.get(x['shape'], '?') for x in seg if x['kind'] == 'cipher')
        if '[' in r['reading'] and not re.search(r'\[=', r['reading']):
            continue  # keyed titles: checked through the span only
        if norm(dec) != norm(r['reading']) and norm(r['reading']) not in norm(dec) and norm(dec) not in norm(r['reading']):
            dec_bad.append((r['id'], r['cipher_groups'], dec, r['reading']))
print('rows whose groups differ from the ledger over their span:', len(span_bad))
for x in span_bad[:15]:
    print('  ', x)
print('sure words whose key decode differs from the printed word:', len(dec_bad))
for x in dec_bad[:25]:
    print('  ', x)
print('holes:')
for r in rows:
    if r['class'] != 'sure':
        print('  ', r['id'], r['class'], r['span'], r['cipher_groups'], r['reading'])
