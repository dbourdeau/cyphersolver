"""SOLNZE C3: the last two figures of each group give a letter. Standard library only.
    python decode.py            write decryption.txt (the text from both copies, then each copy alone)
    python decode.py --check    compare with it"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
M = json.loads(rd('key.json'))['map']
def groups(name):
    g = ' '.join(l for l in rd(name).splitlines() if not l.startswith('#')).split()
    assert g[-2:] == ['3399', '33']           # end mark
    return g[:-2]
one, two = groups('transcription.txt'), groups('transcription_2.txt')
rows = [l.split('\t') for l in rd('collation.tsv').splitlines()[1:]]
assert [r[1] for r in rows if r[1]] == one and [r[2] for r in rows if r[2]] == two
assert all(r[3] in ('', r[1], r[2]) for r in rows)      # no group that stands in neither copy
dec = lambda g: ''.join(M[x[2:]] for x in g)
out = '# Output of the key, not corrected. The first five and the last five letters are padding.\n# 1. From both copies (collation.tsv)\n' + dec([r[3] for r in rows if r[3]])
out += '\n# 2. First copy alone (transcription.txt)\n' + dec(one) + '\n# 3. Second copy alone (transcription_2.txt)\n' + dec(two) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == out
    print('same' if ok else 'DIFFERS', len(one), len(two), sum(1 for r in rows if r[3]), 'groups'); sys.exit(not ok)
f.write_text(out, encoding='utf-8', newline='\n')
