import re, unicodedata, difflib
def norm(g):
    g = ''.join(c for c in unicodedata.normalize('NFD', g.lower()) if not unicodedata.combining(c))
    g = g.replace('j', 'i').replace('y', 'i').replace('v', 'u')
    return re.sub(r'[^a-z?]', '', g)
def lignes(ch):
    for l in open(ch, encoding='utf-8'):
        l = l.split('#')[0].strip()
        if ':' in l:
            r, t = l.split(':', 1); yield r.strip(), t.strip()
def nombres(ch):
    """« 036L.3: 118. 930 {mots} 3?4 » -> [(ligne, [nombres])], mots en clair retires"""
    return [(r, re.findall(r'[0-9?]+', re.sub(r'\{[^}]*\}', ' ', t))) for r, t in lignes(ch)]
def concordants(f1, f2):
    """groupes lus pareil dans les deux copies, alignes sur toute la page : [(ligne copie 1, rang, nombre ou '?')]"""
    a = [(r, i, n) for r, ns in nombres(f1) for i, n in enumerate(ns)]
    b = [n for r, ns in nombres(f2) for n in ns]
    ok = set()
    for i, j, k in difflib.SequenceMatcher(None, [x[2] for x in a], b, autojunk=False).get_matching_blocks(): ok |= set(range(i, i + k))
    return [(r, i, n if z in ok and n.isdigit() else '?') for z, (r, i, n) in enumerate(a)]
