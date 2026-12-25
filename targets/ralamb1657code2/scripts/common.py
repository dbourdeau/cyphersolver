import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent.parent
def read(name): return (HERE / name).read_text(encoding='utf-8')
def parts():
    """{'50L06.2': [signs]}: a line is split at '|' (clear text between two runs)."""
    d = {}
    for l in read('transcription.txt').splitlines():
        if not l.strip() or l[0] == '#': continue
        lid, rest = l.split(' ', 1)
        for i, p in enumerate(rest.split('|'), 1): d[f'{lid}.{i}'] = p.split()
    return d
def norm(s):
    s = s.lower().replace('v', 'u').replace('w', 'u').replace('ij', 'i').replace('j', 'i')
    return re.sub('[^a-zåäö]', '', s)
def runs():
    """[(run id, [signs], gloss letters)]"""
    p, out = parts(), []
    for l in read('gloss.txt').splitlines():
        if not l.strip() or l[0] == '#': continue
        rid, refs, g = [x.strip() for x in l.split(' | ')]
        out.append((rid, refs.split(), [s for r in refs.split() for s in p[r]], norm(g)))
    return out
def load_key(name):
    return {c[0]: c[1] for c in (l.split('\t') for l in read(name).splitlines() if l and l[0] != '#') if c[0] != 'sign'}
def nkey(k): return {s: norm(v) for s, v in k.items()}
