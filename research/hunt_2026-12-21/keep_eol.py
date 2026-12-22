"""Give unchanged entries back their original bytes (main's JSON ledgers have mixed line endings), so the diff shows only real changes."""
import subprocess, re, json
for f in ('catalogue.json', 'research/leads.json', 'CATALOGUE.md'):
    old = subprocess.run(['git', 'show', 'HEAD:' + f], capture_output=True, check=True).stdout
    new = open(f, 'rb').read().replace(b'\r\n', b'\n')
    rx = rb'(?m)^(?=  \{\r?$)' if f.endswith('json') else rb'(?m)^'
    eol = b'\r\n' if old.count(b'\r\n') * 2 > old.count(b'\n') else b'\n'
    have = {}
    for b in re.split(rx, old): have.setdefault(b.replace(b'\r\n', b'\n'), []).append(b)
    out = b''.join(have[b].pop(0) if have.get(b) else b.replace(b'\n', eol) for b in re.split(rx, new))
    assert out.replace(b'\r\n', b'\n') == new
    if f.endswith('json'): json.loads(out)
    open(f, 'wb').write(out)
