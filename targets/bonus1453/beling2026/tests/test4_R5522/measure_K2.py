"""Frozen measurement, test 4 (PROTOCOL_K2.md): key v2 = frozen key K + mapping_K + corrections_v1 (settled on R5519),
applied unchanged to a new blind transcription of R5522. usage: python3 -I measure_K2.py N [--decode]"""
import sys, re, statistics
d = sys.argv[0].rsplit('/', 1)[0] + '/'
sys.path.insert(0, d)
from decode_K import load_key, load_map, first, decode, permuted, render
from measure_K import segments, coverage
key = load_key(d + 'key_K_frozen.tsv'); m = load_map(d + 'mapping_K.tsv'); corr = {}
for l in open(d + 'corrections_v1.tsv'):
    if l.startswith('#') or '\t' not in l: continue
    a, b = l.rstrip('\n').split('\t')[:2]; corr[a] = b; key[('@' + a,)] = b
toks = []; lines = []
for line in open(d + 'letter_R5522.txt'):
    if not re.match(r'^[LM]\d\d:', line): continue
    lt = []
    body = re.sub(r'<clear>.*?</clear>', ' {clear-text} ', line.split(':', 1)[1])
    for raw in body.split():
        t = first(raw)
        if not t: continue
        if raw in corr: lt.append('@' + raw); continue
        if t in corr: lt.append('@' + t); continue
        if raw in m or t in m: t = m.get(raw, m.get(t))
        lt.extend(t.split('+'))
    toks += lt + ['{clear-text}']; lines.append((line[:3], lt))
lex = {w.strip().lower().replace('j', 'i').replace('v', 'u') for w in open(d + 'lex_italian.txt') if w.strip()}
nn = int(sys.argv[1])
res = decode(toks, key)
nulls = sorted(coverage(segments(decode(toks, permuted(key, s))), lex)[0] for s in range(1, nn + 1))
real, tot = coverage(segments(res), lex)
print(f'tokens={len(toks)} holes={sum(1 for r in res if r[0]=="H")} null n={nn} mean={statistics.mean(nulls):.3f} max={nulls[-1]:.3f}')
print(f'REAL coverage={real:.3f} over {tot} spelled letters; nulls at or above: {sum(x >= real for x in nulls)}')
if '--decode' in sys.argv:
    for n, lt in lines: print(n, render(decode(lt, key)))
