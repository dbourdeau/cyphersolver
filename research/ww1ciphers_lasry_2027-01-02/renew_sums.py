"""Renew the SHA256SUMS lines of files this branch changed, only where the line was right at the base commit."""
import subprocess, hashlib
from common import *
BASE = 'b9587978791d'
ch = set(subprocess.run(['git', 'diff', '--name-only', BASE, '--', 'targets'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8').stdout.split('\n'))
new = stale = 0
for top in sorted({c.split('/')[1] for c in ch if c}):
    for f in sorted((ROOT / 'targets' / top).rglob('SHA256SUMS*')):
        if f.parent != ROOT / 'targets' / top and not (f.parent / 'profile.json').exists(): continue      # a list inside a target is frozen evidence
        rel = f.relative_to(ROOT).as_posix(); d = f.parent.relative_to(ROOT / 'targets').as_posix(); raw = f.read_bytes().decode('utf-8'); out = raw
        for m in re.finditer(r'^([0-9a-f]{64})(\s+\*?)(\S.*?)\r?$', raw, re.M):
            p = m[3].removeprefix('./'); p = p if p.startswith('targets/') else f'targets/{d}/{p}'
            if p not in ch or not (ROOT / p).exists(): continue
            now = hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
            if now == m[1]: continue
            old = {hashlib.sha256(subprocess.run(['git', 'show', f'{b}:{p}'], cwd=ROOT, capture_output=True).stdout).hexdigest() for b in (BASE,)}
            if m[1] not in old: stale += 1; print('stale before this branch, left:', rel, m[3]); continue
            out = out.replace(m[0], m[0].replace(m[1], now), 1); new += 1
        if out != raw: f.write_bytes(out.encode('utf-8'))
print('renewed', new, 'stale', stale)
