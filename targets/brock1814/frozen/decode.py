"""Décodage du rapport Brock (L0219/0009 p. 28) avec la clé d'époque KEY.tsv.
Syntaxe des jetons (un jeton par groupe, séparés par des blancs ; lignes '#' = commentaires) :
  NNN        code
  +F / +L    trait au-dessus du premier / dernier chiffre : double la première / dernière lettre
  -Fk / -Lk  k traits sous le premier / dernier chiffre : annule k premières / dernières lettres
  :o         tréma au-dessus (o -> ø)
  =MMM       correction d'époque écrite au-dessus : MMM remplace NNN
  ?          lecture du chiffre douteuse (sans effet sur le décodage)
"""
import re, sys
def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or line.startswith('code'): continue
        p = line.rstrip('\n').split('\t')
        if len(p) >= 3: key[int(p[0])] = (p[1], p[2])
    return key
TOK = re.compile(r'^(\d{3})((?:\+[FL]|-[FL]\d|:o|=\d{3}|\?)*)$')
def parse(tok):
    m = TOK.match(tok)
    if not m: raise ValueError(tok)
    code = int(m.group(1)); mods = re.findall(r'\+[FL]|-[FL]\d|:o|=\d{3}|\?', m.group(2))
    for x in mods:
        if x.startswith('='): code = int(x[1:])
    return code, [x for x in mods if not x.startswith('=') and x != '?']
def apply(val, mods):
    for x in mods:
        if x == '+F': val = val[0] + val
        elif x == '+L': val = val + val[-1]
        elif x.startswith('-F'): val = val[int(x[2:]):]
        elif x.startswith('-L'): val = val[:len(val) - int(x[2:])]
        elif x == ':o': val = val.replace('o', 'ø')
    return val
def tokens(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'): continue
        out += line.split()
    return out
def decode(toks, key):
    """renvoie une liste d'items (kind, text) ; les codes 360/361 annulent 1/2 items précédents"""
    items = []
    for t in toks:
        code, mods = parse(t)
        if code == 360: items = items[:-1]; continue
        if code == 361: items = items[:-2]; continue
        val, kind = key.get(code, ('‹%d›' % code, 'unk'))
        if kind == 'syl': val = apply(val, mods)
        items.append((kind, val))
    return items
if __name__ == '__main__':
    key = load_key(sys.argv[1])
    items = decode(tokens(sys.argv[2]), key)
    print(''.join(v if k in ('syl',) else (' %s ' % v) for k, v in items))
