"""Birago's number code: set each reading against the figures with key.tsv.   python decode.py [--write]
The code does not separate itself (39 = m, 3 9 = in), so the words of the reading choose the split; the script fails if a
figure is left over or a letter has no figure. It writes one line per word: figures, letters, word. Standard library only."""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEY = {}
for l in (H/'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, c, v = l.split('\t'); KEY[c] = (k, v)
def tokens(name):
    t = '\n'.join(l for l in (H/name).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    return [x for x in re.findall(r'\{[^}]*\}|\S+', t) if KEY.get(x, ('',))[0] != 'null']
def norm(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', w).replace('v', 'u')
def words(name):
    t = (H/name).read_text(encoding='utf-8').split('\n\n', 1)[1]
    return re.findall(r'\{[^}]*\}|\S+', t)
def align(tok, wd):
    """all letters of the reading must be used up by the figures, in order"""
    target, owner = [], []
    for i, w in enumerate(wd):
        m = re.search(r'\[[^\]]*\]', w)
        if w[0] == '{': target.append('{'); owner.append(i)
        elif m: target.append(m[0]); owner.append(i)
        else:
            sure = re.sub(r'<[^>]*>', '', w) if '<i>' in w else w
            for c in norm(sure): target.append(c); owner.append(i)
    n, m = len(tok), len(target); seen = {}
    stack = [(0, 0, ())]
    while stack:
        i, j, path = stack.pop()
        if i == n and j == m: return path, owner
        if (i, j) in seen or i >= n: continue
        seen[i, j] = 1
        opts = []
        if tok[i][0] == '{' : opts.append((1, ['{']))
        elif KEY.get(tok[i], ('',))[0] == 'code': opts.append((1, [tok[i]]))
        else:
            if tok[i] in KEY: opts.append((1, list(KEY[tok[i]][1])))
            if i+1 < n and tok[i].isdigit() and tok[i+1].isdigit() and tok[i]+tok[i+1] in KEY and KEY[tok[i]+tok[i+1]][0] == 'figures':
                opts.append((2, [KEY[tok[i]+tok[i+1]][1]]))
        for k, v in opts:
            if target[j:j+len(v)] == v: stack.append((i+k, j+len(v), path+((i, k, j, len(v)),)))
    a, b = max(seen, key=lambda x: x[1]); raise SystemExit(f'no split fits after "{"".join(target[max(0, b-25):b])}" at figures {tok[a:a+12]}')
if __name__ == '__main__':
    for d in ('1571-11-13', '1572-01-08'):
        tok, wd = tokens(f'transcription_{d}.txt'), words(f'reading_{d}.md'); path, owner = align(tok, wd)
        rows = {}
        for i, k, j, n in path: rows.setdefault(owner[j], []).append((''.join(tok[i:i+k]) if tok[i][0] != '{' else 'clear', n))
        out = '# figures of each word, split by decode.py | word of the reading\n' + '\n'.join(' '.join(x for x, _ in rows.get(i, [])) + ' | ' + w for i, w in enumerate(wd)) + '\n'
        f = H/f'decryption_{d}.txt'
        if '--write' in sys.argv: f.write_text(out, encoding='utf-8', newline='\n')
        assert f.read_text(encoding='utf-8') == out
        cw = []; clear = False
        for w in wd:
            if w[0] != '{': cw.append(w)
        holes = sum(1 for w in cw if '[' in w or '<' in w or w.endswith('>'))
        print(d, len(tok), 'signs all used;', len(cw), 'cipher words,', holes, 'holes, share', round(1-holes/len(cw), 3))
