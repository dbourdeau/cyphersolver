"""Own replay (not the contributor's script) for Craig Vander Galien's edition of Figueroa to Alba, Genoa, 20 Aug 1548 (AGS
Estado 1380, ff. 7-8, issue #1386): applies his frozen key plus the 1548 overlay (key files filed under
targets/eraso1552/contributor_cvg/key/) to the sign ledger figueroa1548/tokens_final.tsv, line by line, and compares the result with
the printed reading figueroa1548/plaintext_final.txt (spaces, brackets and doubt marks removed). It tests that ledger, key and
printed reading agree with one another, not that the ledger agrees with the images (PARES was not reachable). Also counts the
signs of K4.tsv (this folder's key of 14 Nov 2026) whose label also occurs in his key and the share with the same value.
Run from the repository root: python -I targets/eraso1552/replay/replay_1548.py"""
import json, csv, collections, re, difflib
K = 'targets/eraso1552/contributor_cvg/key/'
k = json.load(open(K + 'key_frozen.json', encoding='utf-8')); ov = json.load(open(K + '1548-final-changes.json', encoding='utf-8'))
tab = {}
for sec in ('letters', 'doubles', 'syllables', 'nomenclator'):
    tab.update(k[sec])
base = dict(tab)
for sec in ov:
    tab.update(ov[sec])
rows = list(csv.DictReader(open('targets/eraso1552/figueroa1548/tokens_final.tsv', encoding='utf-8'), delimiter='\t'))
print('ledger rows', len(rows), dict(collections.Counter(r['kind'] for r in rows)), dict(collections.Counter(r['split'] for r in rows)))
out = collections.defaultdict(str); miss = collections.Counter()
for r in rows:
    key = (int(r['image']), int(r['cipher_line']))
    if r['kind'] in ('cipher', 'nomenclator'):
        v = tab.get(r['shape'])
        if v is None:
            miss[r['shape']] += 1; v = '?'
        out[key] += v if r['kind'] == 'cipher' else '[' + v + ']'
pt = {}
for l in open('targets/eraso1552/figueroa1548/plaintext_final.txt', encoding='utf-8'):
    m = re.match(r'(\d+)\.(\d+) (.*)', l)
    if m:
        pt[(int(m.group(1)), int(m.group(2)))] = m.group(3)
def clean(s):
    s = re.sub(r'\[[^\]]*\]', '', s)
    return re.sub(r'\W', '', re.sub(r'[‹›?⟦⟧·\[\]{}]', '', s).lower())
same = tot = 0; w = 0.0
for key in sorted(pt):
    a, b = clean(out.get(key, '')), clean(pt[key])
    same += a == b; tot += len(b); w += difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() * len(b)
print('printed lines', len(pt), '| lines identical after cleaning', same, '| length-weighted ratio %.3f' % (w / tot))
print('signs with no value in the key (overlay applied):', dict(miss))
ours = {}
for l in open('targets/figueroa1534/validation/K4.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if not l.startswith('#') and len(p) > 1 and p[0] != 'label':
        ours[p[0]] = p[1].split('|')
both = [x for x in base if x in ours and not x.startswith('{')]
print('labels in both keys (label vocabularies differ):', len(both), '| same value:', sum(1 for x in both if base[x] in ours[x]))
