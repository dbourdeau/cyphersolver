import re, unicodedata, difflib, csv
def norm(g):
    g = g.lower().replace('ß', 'ss')
    g = ''.join(c for c in unicodedata.normalize('NFD', g) if not unicodedata.combining(c)).replace('j', 'i').replace('y', 'i').replace('v', 'u')
    return re.sub(r'[^a-z]', '', g)
def cle(f, grades='AB', borne=723):
    out = {}
    for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t'):
        if r and r[0].isdigit() and r[2] in grades and int(r[0]) < borne:
            v = norm(re.sub(r'\(.*', '', r[1]))
            if v: out[int(r[0])] = v
    return out
def jetons(ligne):
    """suite de nombres (str, noeud couche w -> 8, barres ecartes, ajouts gardes) et de mots '{'"""
    l = re.sub(r'\[barre:[^\]]*\]', ' ', ligne).replace('[ajout:', ' ').replace(']', ' ').replace('[marge', ' ')
    out = []
    for t in re.findall(r'\{[^}]*\}|[0-9w_?]+(?:=\S+)?', l):
        if t[0] == '{': out.append('{')
        else:
            t = t.split('=')[0].replace('w', '8')
            if re.search(r'\d|_', t): out.append(t)
    return out
def pages(f):
    out = {}
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or ':' not in l: continue
        r, t = l.split(':', 1); p = r.strip().split('.')[0]
        if '.m' in r: continue            # marges : hors mesure
        out.setdefault(p, []).extend(jetons(t))
    return out
def communs(a, b):
    """nombres de a lus pareil dans b, sans doute ; None sinon ; '{' garde"""
    r = [None if x != '{' else '{' for x in a]
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n):
            if a[i+k].isdigit(): r[i+k] = a[i+k]
    return r
