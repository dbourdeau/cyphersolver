"""Runs of images 117 and 122-125 (runs_117_122_125.json): write the mechanical decryption, check that every departure of
the marked reading is marked, and count the words. python3 -I scripts/check_117_122_125.py [--write]"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from decrypt import load_key, decrypt, HERE

TOK = re.compile(r'\{([a-z])/([a-z]?)\}|\{\+([a-z])\}|\[\.\.\.\|([a-z]+)\]|([a-z])|(\s)')


def mech(reading):
    out, pos = [], 0
    for m in TOK.finditer(reading):
        if m.start() != pos:
            raise ValueError(f'unparsed text at {pos}: {reading!r}')
        pos = m.end()
        out.append(m.group(1) or m.group(4) or m.group(5) or '')
    if pos != len(reading):
        raise ValueError(f'unparsed tail: {reading!r}')
    return ''.join(out)


kw, sv = load_key()
rows = json.load(open(HERE / 'runs_117_122_125.json', encoding='utf8'))
bad, tot, lines, signs = 0, {}, [], []
for doc, run, s, reading, *_ in rows:
    m = decrypt(s, kw, sv)
    if m != mech(reading):
        bad += 1
        print('FAIL', run, m, mech(reading))
    c = tot.setdefault('117' if doc == '117' else '124 right, 125' if doc == '125' or run in ('124.7', '124.8', '124.9', '124.10', '124.11') else '122, 123, 124 left', [0, 0, 0, 0])
    c[3] += len(s)
    for w in reading.split():
        c[2 if w.startswith('[') else 1 if '{' in w else 0] += 1
    lines.append(f'{run}\t{m}')
    signs.append(f'{run}\t{s}')
if '--write' in sys.argv:
    (HERE / 'decryption_117_122_125.txt').write_text(
        '# mechanical decryption, key.tsv, key restarted per run (scripts/check_117_122_125.py --write)\n' + '\n'.join(lines) + '\n', encoding='utf8')
for k, (v, ch, h, n) in tot.items():
    print(f'{k}: {n} cipher letters; words {v + ch + h}: {v} verbatim, {ch} marked, {h} hole')
a = [sum(c[i] for c in tot.values()) for i in range(4)]
print(f'all: {len(rows)} runs, {a[3]} cipher letters; words {sum(a[:3])}: {a[0]} verbatim, {a[1]} marked, {a[2]} hole')
print('all marks accounted for' if not bad else f'{bad} run(s) with unmarked departures')
sys.exit(1 if bad else 0)
