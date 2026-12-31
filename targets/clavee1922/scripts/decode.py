"""Apply the Clave E table of targets/servin1923/key.tsv to our transcription.txt and write decryption.txt.
python scripts/decode.py
key_local.tsv adds values found in these letters (marked * in the output so they are not taken for the frozen key).
Output per run: the raw values joined, '·' = no value in the key, '?' = group not read, (X) = typed in clear,
xNN = group struck out on the paper."""
import pathlib
T = pathlib.Path(__file__).resolve().parent.parent
KEYFILE = T.parent / 'servin1923' / 'key.tsv'
KEY = {}
for l in KEYFILE.read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#':
        k, g, p, _ = l.split('\t')
        if k == 'E': KEY[g] = p
LOCAL = {}
for l in (T / 'key_local.tsv').read_text(encoding='utf-8').splitlines():
    if l and l[0] != '#':
        q, g, p = l.split('\t')[:3]; LOCAL[(q, g)] = p
def val(q, g):
    if g.startswith('('): return g.lower()
    if g.startswith('x'): return '[' + g[1:] + ' struck]'
    if '?' in g: return '?'
    for k in ((q, g), ('*', g)):
        if k in LOCAL: return LOCAL[k] + '*'
    return KEY.get(g, '·')
def runs():
    out = []
    for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            f = l.split('\t'); out.append((f[0], f[1], f[2].split('-')))
    return out
if __name__ == '__main__':
    lines = ['# Raw output of targets/servin1923/key.tsv (and key_local.tsv, marked *) on transcription.txt. · = no value, ? = not read.']
    for q, r, gs in runs():
        lines.append(f'{q}\t{r}\t' + ' '.join(val(q, g) for g in gs))
    (T / 'decryption.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\n'.join(lines[-40:]))
