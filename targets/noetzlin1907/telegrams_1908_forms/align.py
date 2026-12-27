"""Compare the 1908 telegram forms with the code column of the typed lists. Standard library only.
    python align.py           writes alignment.tsv (every difference)
    python align.py --check   checks it and prints the counts
Accents and capitals are left out, and so is the signature at the end."""
import difflib, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
SIGN = {'frontignan', 'maraskino', 'maraschino', 'noetzlin'}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
def words(l): return [w for w in map(fold, l) if w]
def cut(w):
    while w and w[-1] in SIGN: w = w[:-1]
    return w
forms, cur = {}, []
for l in (H / 'forms.txt').read_text(encoding='utf-8').splitlines():
    if l[:1] == '#':
        m = re.match(r'# (\d+)', l); cur = forms.setdefault(int(m[1]), []) if m else []
    else: cur += l.split()
lists = {}
for l in (H.parent / 'lists_1908_raw.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1] != '#':
        p = l.split('\t')
        if p[0].isdigit() and len(p) > 1: lists.setdefault(int(p[0]), []).extend(re.sub(r'\[[^]]*\]|\([^)]*\)', ' ', p[1]).split())
out, tot = ['telegram\tkind\tform\tlist'], [0, 0, 0]; table = []
for l in (H / 'telegrams.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1] == '#' or l.startswith('telegram'): continue
    t, f, no, ls = l.split('\t')
    a = cut(words([w for i in f.split(',') for w in forms[int(i)]])); b = cut(words([w for i in ls.split(',') for w in lists.get(int(i), [])]))
    e = 0
    for op, i, j, k, m in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if op == 'equal': e += j - i
        else: out.append(f"{t}\t{'other' if op == 'replace' else 'form only' if op == 'delete' else 'list only'}\t{' '.join(a[i:j])}\t{' '.join(b[k:m])}")
    table.append((t, len(a), len(b), e)); tot = [tot[0] + len(a), tot[1] + len(b), tot[2] + e]
txt = '\n'.join(out) + '\n'
if __name__ == '__main__':
    if '--check' in sys.argv:
        assert (H / 'alignment.tsv').read_text(encoding='utf-8') == txt, 'alignment.tsv differs'
        for r in table: print(*r, sep='\t')
        print(f'{len(table)} telegrams: {tot[0]} words on the forms, {tot[1]} in the lists, {tot[2]} equal ({tot[2]/tot[0]:.3f})')
    else: open(H / 'alignment.tsv', 'w', encoding='utf-8', newline='\n').write(txt)
