"""Own replay (not the contributor's script) for Viktor Kvant's Cantersten 1648 deposit (issue #1375). For each page of his
adjudicated transcription it counts cipher tokens by line type (CT = cipher under the chancery's interlinear gloss, C = bare),
applies his letter table (nyckel_1648.tsv, small groups 1-115) to the CT lines and compares the result with the gloss
(difflib ratio on letters, w/v and i/j folded, nomenclator groups above 115 left out of the decode and of nothing else), and
counts how many bare small groups the table gives a letter to. Run from the repository root:
python -I targets/cantersten1648/replay/replay_key.py"""
import glob, re, difflib
K = 'targets/cantersten1648/contributor_kvant/'
key = {}
for l in list(open(K + 'nyckel_1648.tsv', encoding='utf-8'))[1:]:
    p = l.rstrip('\n').split('\t')
    key[p[0]] = p[1]
def fold(s):
    s = s.lower().replace('v', 'w').replace('j', 'i')
    return re.sub(r'[^a-zåäöw]', '', s)
def toks(s):
    return [t.strip('?~') for t in s.split() if t.strip('?~').isdigit()]
print('table: %d groups with a letter' % len(key))
tot = dict(tok=0, ct=0, c=0, low=0, lowkey=0, big=0)
for f in sorted(glob.glob(K + 'D/*.tsv')):
    rows = [l.rstrip('\n').split('\t') for l in list(open(f, encoding='utf-8'))[1:]]
    P = G = ''
    ctt = ct = c = low = lowkey = big = 0
    for r in rows:
        ts = toks(r[2])
        if r[1] == 'CT':
            ctt += len(ts)
            P += fold(''.join(key.get(t, '') for t in ts if int(t) <= 115))
            G += fold(r[3])
        elif r[1] == 'C':
            c += len(ts)
            for t in ts:
                if int(t) <= 115:
                    low += 1
                    lowkey += t in key
                else:
                    big += 1
    n = sum(len(toks(r[2])) for r in rows)
    sm = difflib.SequenceMatcher(None, P, G, autojunk=False).ratio() if G else float('nan')
    print('%-10s tokens %4d | under gloss %4d | bare %4d (small %3d with a letter %3d, above 115: %2d) | letters from table vs gloss, ratio %.3f'
          % (f.split('/')[-1], n, ctt, c, low, lowkey, big, sm))
    tot['tok'] += n; tot['ct'] += ctt; tot['c'] += c; tot['low'] += low; tot['lowkey'] += lowkey; tot['big'] += big
print('TOTAL tokens %(tok)d | under gloss %(ct)d | bare %(c)d (small %(low)d with a letter %(lowkey)d, above 115: %(big)d)' % tot)
# the strides claimed for the rows of the table: +37 for 4-13, 31-40 and 41-50; +28 for 63-77 (-> 91-105)
for a, b, d in ((4, 13, 37), (31, 40, 37), (41, 50, 37), (63, 77, 28)):
    pairs = [(str(k), str(k + d)) for k in range(a, b + 1) if str(k) in key and str(k + d) in key]
    same = sum(1 for x, y in pairs if key[x] == key[y])
    print('stride +%d on %d-%d: %d of %d groups carry the same letter in the table' % (d, a, b, same, len(pairs)))
