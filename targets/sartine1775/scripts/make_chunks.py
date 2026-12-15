"""Build paragraph chunks for the 14 Aug 1775 pair from a cipher transcription and the plain transcription.
Usage: python3 -I make_chunks.py cipher.txt plain.txt out.json"""
import sys, json, re
CSTART = ['f153r.1', 'f153v.17', 'f154v.16', 'f155v.2', 'f155v.12', 'f156r.12', 'f156v.8', 'f157r.10']
PSTART = ['f158r.1', 'f158r.15', 'f158v.7', 'f158v.20', 'f158v.27', 'f159r.8', 'f159r.17', 'f159r.29']
def lines(p):
    for line in open(p, encoding='utf-8'):
        line = line.split('  #')[0].rstrip()
        if not line or line.startswith('#') or line.startswith('CLEAR'): continue
        lab, _, rest = line.partition(' '); yield lab, rest
def toks(rest):
    out = []
    for g in rest.split():
        if '{struck}' in g: continue
        g = re.sub(r'\{corr:[^>]*>([^}]*)\}', '', g)
        out.append(g.split('_')[0])
    return out
def clean_plain(t):
    t = re.sub(r'\[struck:[^\]]*\]', '', t); t = re.sub(r'\[interl\.: *([^\]]*)\]', r'\1', t)
    t = re.sub(r'\[blot\]', '', t); t = re.sub(r'\[([a-z]+)\]', r'\1', t); t = re.sub(r'\[\.\.\]', '', t)
    return t.replace('—', ' ').replace('=', '')
C = list(lines(sys.argv[1])); P = list(lines(sys.argv[2]))
chunks = []
for k in range(8):
    ci = [i for i, (l, _) in enumerate(C) if l == CSTART[k]][0]; cj = [i for i, (l, _) in enumerate(C) if l == CSTART[k + 1]][0] if k < 7 else len(C)
    pi = [i for i, (l, _) in enumerate(P) if l == PSTART[k]][0]; pj = [i for i, (l, _) in enumerate(P) if l == PSTART[k + 1]][0] if k < 7 else len(P)
    cip = sum((toks(r) for _, r in C[ci:cj]), []); pl = ' '.join(clean_plain(r) for _, r in P[pi:pj])
    chunks.append({'id': f'1775P{k+1} {CSTART[k]}', 'cipher': cip, 'plain': pl, 'labels': [l for l, _ in C[ci:cj]]})
json.dump(chunks, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
for c in chunks: print(c['id'], len(c['cipher']), len(re.sub('[^A-Za-z]', '', c['plain'])))
