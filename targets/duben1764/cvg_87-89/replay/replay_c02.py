"""Own replay (not the contributor's script) for Craig Vander Galien's reading of K 259 images 87-89 (issue #1389). Applies the
repository's own System A key (targets/duben1764/sysA_1616/keyc02/key_c02.json; the contributor's key_c02 has the same SHA-256) to
his second-pass transcription (documents/87-89_v2.txt) and
 (1) counts how many non-null groups of 101 and above the key gives a value to (he reports 974 of 1,150, 84.70%);
 (2) counts 6-letter windows of the decode, taken inside one physical line over mapped groups only, that occur in the Swedish
     clear text of images 85-86 (documents/85-86-swedish_v2.txt), for the reserved images 88-89, against 1,999 draws that shuffle
     the order of the groups inside each line (his reported figure with his own window rules: 168 of 456, row-shuffle maximum 11;
     the definition of an eligible window may differ from ours, so only the order of magnitude is comparable).
Diacritic marks (a ring or diaeresis attached to a number) and slash word separators are dropped before decoding, as in his
protocol. Run from the repository root: python -I targets/duben1764/cvg_87-89/replay/replay_c02.py"""
import json, re, random, unicodedata
R = 'targets/duben1764/'
key = {int(k): v for k, v in json.load(open(R + 'sysA_1616/keyc02/key_c02.json', encoding='utf-8')).items()}
def norm(s):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower()))
lines = []
for l in open(R + 'cvg_87-89/documents/87-89_v2.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    name, _, rest = l.rstrip('\n').partition(' ')
    rest = re.sub(r'\{ins:[^}]*\}', '', rest)
    g = [int(re.sub(r'\D', '', t)) for t in rest.split() if re.sub(r'\D', '', t) and t not in ('/', '=')]
    lines.append((name, g))
allg = [x for _, g in lines for x in g]
nonnull = [x for x in allg if x >= 101 and key.get(x, [''])[0] != '']
mapped_ge101 = [x for x in allg if x >= 101 and x in key and key[x][0] != '']
print('lines', len(lines), '| groups', len(allg), '| groups >= 101 not null by the key', len(mapped_ge101), 'of', sum(1 for x in allg if x >= 101))
print('groups >= 101 with an entry in the key:', sum(1 for x in allg if x >= 101 and x in key),
      '| key entries with a value for the groups used: %.1f%%' % (100.0 * len(mapped_ge101) / max(1, sum(1 for x in allg if x >= 101))))
clear = ''.join(norm(re.sub(r'^\S+\s', '', l)) for l in open(R + 'cvg_87-89/documents/85-86-swedish_v2.txt', encoding='utf-8')
                if l[:2] in ('85', '86'))
sixg = set(clear[i:i + 6] for i in range(len(clear) - 5))
def windows(g):
    s = ''.join(norm(key[x][0]) if x in key else '#' for x in g)
    return [w for w in (s[i:i + 6] for i in range(len(s) - 5)) if '#' not in w]
def hits(ls):
    w = [w for g in ls for w in windows(g)]
    return sum(1 for x in w if x in sixg), len(w)
res = [g for n, g in lines if n[:2] in ('88', '89')]
h, n = hits(res)
rng = random.Random(52087)
mx = 0; cnt = 0
for _ in range(1999):
    sh = [rng.sample(g, len(g)) for g in res]
    hh, _ = hits(sh)
    mx = max(mx, hh); cnt += hh >= h
print('88-89: %d of %d windows occur in the clear of 85-86; row-shuffle maximum over 1,999 draws %d; draws >= observed: %d' % (h, n, mx, cnt))
h87, n87 = hits([g for nm, g in lines if nm[:2] == '87'])
print('87 alone: %d of %d' % (h87, n87))
