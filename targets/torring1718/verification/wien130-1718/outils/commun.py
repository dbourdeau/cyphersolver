import re, unicodedata, difflib
def norm(g):
    g = g.lower().replace('ß', 'ss')
    g = ''.join(c for c in unicodedata.normalize('NFD', g) if not unicodedata.combining(c)).replace('j', 'i').replace('y', 'i')
    g = re.sub(r'[^a-z?]', '', g)
    return g[:1] + g[1:].replace('v', 'u')
def lignes(ch):
    for l in open(ch, encoding='utf-8'):
        l = l.split('#')[0].strip()
        if ':' in l:
            r, t = l.split(':', 1); yield r.strip(), t.strip()
def lire_mots(ch):
    """St. Petersburg, vues 123-124 : « 123.7: Meister = 943.245 » -> [(nombre, mot)]"""
    out = []
    for r, t in lignes(ch):
        if '=' in t:
            m, g = t.rsplit('=', 1); out += [(n, norm(m)) for n in re.split(r'[.\s]+', g.strip()) if n]
    return out
def lire_gloses(ch):
    """Wien 144 : « 102L.5: 12=ver 45=te {mot en clair} » -> {page: [(nombre, glose)]}"""
    out = {}
    for r, t in lignes(ch):
        t = re.sub(r'\{[^}]*\}', ' ', t)
        for x in t.split():
            n, _, g = x.partition('='); out.setdefault(r.split('.')[0], []).append((n, norm(g) or '?'))
    return out
def lire_suite(ch):
    """Vieregg, vues 059-060 : « 059.3: 12 45 {mot en clair} » -> {vue: [nombre ou {mot}]}"""
    out = {}
    for r, t in lignes(ch):
        out.setdefault(r.split('.')[0], []).extend(re.findall(r'\{[^}]*\}|[0-9?]+', t))
    return out
def apparier(a, b, cle=lambda t: t[0]):
    m = difflib.SequenceMatcher(None, [cle(t) for t in a], [cle(t) for t in b], autojunk=False)
    return [(a[i+k], b[j+k]) for i, j, n in m.get_matching_blocks() for k in range(n)]
