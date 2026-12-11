# compare_gloss_global.py: ONE global word alignment of the whole frozen gloss stream (vol 31 pp.69-76, in page order)
# against the whole #453 reading stream (cipher segments in folio order). Avoids window artefacts of compare_gloss.py.
# Usage (from any folder): python3 -I targets/bonde1676/gloss_vol31/compare_gloss_global.py [reading.md]
# Paths are relative to this script. The filed run (COMPARE_GLOBAL_v1_0.tsv) used the #453 reading as filed,
# md5 255ae6e411e2384238922f4da33221df; pass that file as the argument to reproduce it exactly. Without an argument
# the script reads ../readings/memorial_1676-10-06.md as it now stands on main.
import re, sys, difflib, collections, hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, 'GLOSS_TX_v1_0.txt')
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'readings', 'memorial_1676-10-06.md')
assert hashlib.md5(open(G,'rb').read()).hexdigest() == '7c131340c2879f3bd0856724c5aa0757'
print('# #453 reading file md5', hashlib.md5(open(R,'rb').read()).hexdigest())
import unicodedata
def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    w = re.sub(r'[^a-z]', '', w).replace('v', 'u').replace('j', 'i').replace('y', 'i')
    return re.sub(r'(.)\1+', r'\1', w)
body = open(R, encoding='utf-8').read().split('## Reading', 1)[1]
up = []; folio = '?'
for m in re.finditer(r'\[f\.([^\],:]+)[^\]]*\]|\*([^*]+)\*', body):
    if m.group(1): folio = m.group(1); continue
    for raw in m.group(2).replace("'", ' ').split():
        if re.fullmatch(r'\[\d+[^\]]*\]?[.,;:]?', raw) or re.fullmatch(r'[A-Za-zé]*\]', raw) and ':' in m.group(2): pass
        n = norm(re.sub(r'\[\d+[^\]]*\]', '', raw).replace('[', '').replace(']', ''))
        up.append(dict(raw=raw, n=n, folio=folio))
up = [u for u in up if u['n']]
gl = []
for l in open(G, encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    pid, cip, g = [x.strip() for x in l.split('|', 2)]
    if g.startswith('NONE'): continue
    for part in g.split(';'):
        part = re.sub(r'@.*', '', part); part = re.sub(r'letter gloss over [^:]*:\s*[a-z ]+', '', part)
        part = re.sub(r'\[[^\]]*\]|\([^)]*\)', '', part).replace('?', '')
        for raw in part.replace("'", ' ').split():
            n = norm(raw)
            if n: gl.append(dict(raw=raw, n=n, page=pid.split('/')[0], line=pid))
sm = difflib.SequenceMatcher(None, [g['n'] for g in gl], [u['n'] for u in up], autojunk=False)
T = collections.defaultdict(collections.Counter); D = []
def close(a, b): return difflib.SequenceMatcher(None, a, b).ratio() >= 0.75
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op == 'equal':
        for g in gl[a1:a2]: T[g['page']]['agree'] += 1
        continue
    G_ = gl[a1:a2]; U = up[b1:b2]
    if op == 'replace' and len(G_) == len(U):
        for g, u in zip(G_, U):
            k = 'agree_spelling' if close(g['n'], u['n']) else 'differ'
            T[g['page']][k] += 1; D.append((k, g['line'], g['raw'], u['raw'], u['folio']))
        continue
    pg = G_[0]['page'] if G_ else (gl[a1-1]['page'] if a1 else '69')
    if op == 'insert':
        T[pg]['ours_only(gloss missing)'] += len(U); D.append(('gloss-missing', (gl[a1-1]['line'] if a1 else '-'), '-', ' '.join(u['raw'] for u in U), U[0]['folio']))
    elif op == 'delete':
        for g in G_: T[g['page']]['gloss_only'] += 1
        D.append(('gloss-only', G_[0]['line'], ' '.join(g['raw'] for g in G_), '-', up[b1-1]['folio'] if b1 else '-'))
    else:
        for g in G_: T[g['page']]['differ'] += 1
        D.append(('differ-block', G_[0]['line'], ' '.join(g['raw'] for g in G_), ' '.join(u['raw'] for u in U), U[0]['folio']))
print('# gloss words %d; #453 reading cipher words %d' % (len(gl), len(up)))
print('# TALLY per vol 31 page (gloss words): agree = same word after normalising accents/case/u-v/i-j-y/doubled letters; agree_spelling = same word, spelling variant; differ = different word; gloss_only = gloss word with no counterpart in #453; ours_only = #453 words with no gloss counterpart (gloss missing or my transcription skipped)')
tot = collections.Counter()
for p in ['69','70L','70R','71','72','73L','73R','74','75','76L','76R']:
    print('#', p, dict(T[p])); tot.update(T[p])
print('# TOTAL', dict(tot))
print('\nkind\tgloss line\tgloss (vol31)\t#453 reading\tupstream folio')
for d in D: print('\t'.join(d))
