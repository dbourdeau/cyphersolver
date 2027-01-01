"""SOLVED_CATALOGUE.md and SOLVED_RANKING.md after v11_apply.py: the extent of rows whose every folder is now read (or not read)."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'docs'))
import v11_prose as V, _methods as M
moved = json.loads((HERE / 'v11_classes.json').read_text(encoding='utf-8'))
cls = {p.parent.name: (json.loads(p.read_text(encoding='utf-8')).get('outcome') or {}).get('class') for p in (ROOT / 'targets').glob('*/profile.json')}
page = {s: pathlib.Path(p).parent.name for s, p in M.profile_paths().items()}
for name in ('SOLVED_CATALOGUE.md', 'SOLVED_RANKING.md'):
    raw = (ROOT / name).read_bytes().decode('utf-8')
    nl = '\r\n' if '\r\n' in raw else '\n'
    L, n, down, sec2 = raw.split(nl), 0, 0, []
    sec = ''
    for i, l in enumerate(L):
        if l.startswith('## '): sec = l
        if not l.startswith('|'): continue
        fs = set(re.findall(r'targets/([\w-]+)', l)) | {page.get(s, s) for s in re.findall(r'\.com/([\w-]+)\.html', l)}
        if fs and any(moved.get(f) == 'read' for f in fs) and all(cls.get(f) in ('read', 'already solved') for f in fs):
            new = V.fix(re.sub(r'(\| )partial(?=[ ;:,(|·])', r'\1complete', l))
            new = re.sub(r'(\| complete \()read in part, open avenues', r'\1open avenues', new)
            if sec.startswith('## 2.'): sec2.append(l[:90])
        elif fs and all(moved.get(f) == 'not read' for f in fs):
            new = re.sub(r'(\| )partial(?=[ ;:,(|·])', r'\1none, text not read', l)
            down += new != l
        else: continue
        if new != l: L[i] = new; n += 1
    print(name, 'rows changed', n, 'down', down, 'section 2 rows now read', len(sec2))
    if '--write' in sys.argv: (ROOT / name).write_bytes(nl.join(L).encode('utf-8'))
