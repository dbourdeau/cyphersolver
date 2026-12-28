"""Page rule for the Diccionario Cryptographico (Lisbon, 1890). python decode.py writes decryption.txt; --check compares it, the pages of key.tsv and words.tsv. Standard library only."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
def page(g):
    """group d1 d2 d3 d4 d5: label d2 d3 d4, line d1 d5. The label counts by 2 or by 3 in blocks of 50 pages."""
    n = int(g[1:4]); r = None
    for a, b, step, c in ((1, 50, 2, 99), (51, 100, 3, 55), (101, 150, 2, 163), (151, 200, 3, 19), (201, 236, 2, 227)):
        q, rest = divmod(n - c, step)
        if not rest and a <= q <= b: r = q
    return (r + 2 * (r > 214), int(g[0] + g[4])) if r else None      # places stand on pp. 217-238
def rows(n): return [l.split('\t') for l in (H / n).read_text(encoding='utf-8').splitlines() if l[0] != '#'][1:]
KEY = {r[0]: r for r in rows('key.tsv')}
T = [l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#']
out = '# Output of the key, nothing corrected. <> = from the code book; the rest is in clear.\n' + ''.join(re.sub(r'\d{5}', lambda m: '<' + KEY[m[0]][3] + '>', l) + '\n' for l in T)
f = H / 'decryption.txt'
if '--check' not in sys.argv: f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
for g, r in KEY.items():
    p = page(g); assert (p is None) == (r[1] == '-') and (p is None or p == (int(r[1]), int(r[2]))), g
G = re.findall(r'\d{5}', ' '.join(T)); W = rows('words.tsv')
assert G == [g for r in W for g in r[1].split()], 'words.tsv does not follow the telegram'
print('decryption.txt', 'same' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
print(len(G), 'groups,', sum(page(g) is not None for g in G), 'with a page;', sum(r[2] == 'read' for r in W), 'of', len(W), 'words straight from the key')
