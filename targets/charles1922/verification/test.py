"""Apply keys to the frozen transcription. usage: test.py transcription.tsv lexicon.txt keydir [key.tsv shelfmark]"""
import sys, os, csv, random, unicodedata, collections
tr, lexf, kd = sys.argv[1:4]

def norm(s):
    s = s.lower().replace('ñ', '\x01')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return ''.join(c for c in s if c.isalpha() or c == '\x01').replace('\x01', 'ñ')

LEX = {norm(w) for w in open(lexf, encoding='utf-8')}
LEX = {w for w in LEX if len(w) >= 4}
MAXL = max(map(len, LEX))
letters = collections.OrderedDict()
for r in csv.DictReader(open(tr, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    letters.setdefault(r['shelfmark'], []).append((r['run'], r['clear_before'], r['groups'].split('-')))

HEAD = {'code', 'cipher', 'group', 'position_mod_3'}
def load(path):
    out = collections.defaultdict(dict)
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = [x.strip() for x in line.rstrip('\n').split('\t')]
        if p[0] in HEAD or len(p) < 2:
            continue
        # a first column that names a table (letters, 3+ rows share it, second column is a code)
        if len(p) > 2 and (len(p[0]) > 2 or p[0] == 'E') and not p[0].isdigit():
            sec, code, val = p[0], p[1], p[2]
        else:
            sec, code, val = '', p[0], p[1]
        v = norm(val)
        if v:
            out[sec].setdefault(code, v)
    return out

def look(k, g):
    if g in k: return k[g]
    if g.lower() in k: return k[g.lower()]
    if g.isdigit():
        for a in (g.lstrip('0'), g.zfill(2)):
            if a in k: return k[a]
    return None

def cover(s):
    n = len(s); best = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = best[i + 1]
        for l in range(4, min(MAXL, n - i) + 1):
            if s[i:i + l] in LEX and l + best[i + l] > b:
                b = l + best[i + l]
        best[i] = b
    return best[0]

def score(k, runs):
    c = t = have = g = 0
    for _, _, gr in runs:
        s = ''
        for x in gr:
            v = look(k, x); g += 1
            if v is None: s += '.'
            else: s += v; have += 1
        c += cover(s); t += len(s)
    return c / t, have / g

keys = {}
only = sys.argv[4] if len(sys.argv) > 4 else None
if only:
    for sec, k in load(only).items(): keys[os.path.basename(only) + (':' + sec if sec else '')] = k
else:
    for f in sorted(os.listdir(kd)):
        for sec, k in load(os.path.join(kd, f)).items():
            if len(k) >= 8: keys[f + (':' + sec if sec else '')] = k
want = sys.argv[5:] or list(letters)
for sm in want:
    print('==', sm)
    res = []
    for name, k in keys.items():
        sc, fill = score(k, letters[sm])
        res.append((sc, fill, name))
    res.sort(reverse=True)
    for sc, fill, name in res[:6]:
        k = keys[name]; best = 0
        if fill >= 0.8:
            rnd = random.Random(2712)
            for _ in range(200):
                v = list(k.values()); rnd.shuffle(v)
                best = max(best, score(dict(zip(k, v)), letters[sm])[0])
        ok = fill >= 0.8 and sc >= 0.5 and sc >= best + 0.20
        print(f'{name:58s} score {sc:.3f} filled {fill:.3f} best shuffled {best:.3f} {"ACCEPTED" if ok else "-"}')
        if ok:
            for run, ctx, gr in letters[sm]:
                print('   ', run, '|', ctx, '|', ' '.join(look(k, x) or '<' + x + '>' for x in gr))
