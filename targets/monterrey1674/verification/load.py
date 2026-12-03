"""Load a helper's cipher TSV into a token list with positions."""
import re
def load(path):
    toks = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        parts = line.split('\t')
        if len(parts) < 4:
            continue
        m = re.search(r'p(\d{3})', parts[0]) or re.search(r'^(\d{3})', parts[0])
        img = m.group(1)
        side, ln, body = parts[1], parts[2], parts[3]
        # pull out braces
        for m in re.finditer(r'\{[^}]*\}|\S+', body):
            t = m.group(0)
            toks.append((t, f'{img}{side}{ln}'))
    return toks
def norm(t, reader=None):
    """Light normalisation for comparison: drop '?', unify sign names."""
    t = t.replace('?', '')
    t = t.replace('#inf', 'x').replace('#tl', 'f').replace('#sbar', 'f')
    return t
