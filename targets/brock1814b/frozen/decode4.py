"""Décodage des rapports Brock 9-10/1/1814 (L0219/0009 p. 22-27) avec le livre de code 4000-4592 (L0221/0003 p. 61-64).
Jetons (un par groupe, séparés par des blancs ; '#' = commentaire) :
  NNNN       code
  +F / +L    trait au-dessus du/des premiers / derniers chiffres : double la première / dernière lettre
  -Fk / -Lk  k traits sous le premier / dernier chiffre : annule k premières / dernières lettres
  =MMMM      correction d'époque écrite au-dessus : MMMM remplace NNNN
  ?          lecture douteuse (sans effet)
Valeurs de KEY : 'mot,suffixe' -> seule la forme de base (avant la virgule) est prise ; '?' final retiré.
Types : num (4001-4029), punct (4030-4032), name (4531-4589 sauf 4584), null (4000, 4590-4592), syl (le reste)."""
import re
def kind(c):
    if c in (4000, 4590, 4591, 4592): return 'null'
    if 4001 <= c <= 4029: return 'num'
    if 4030 <= c <= 4032: return 'punct'
    if 4531 <= c <= 4589 and c not in (4580, 4581, 4584): return 'name'
    return 'syl'
def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip() or line.startswith('code'): continue
        p = line.rstrip('\n').split('\t')
        c = int(p[0]); v = p[1].split(',')[0].rstrip('?').strip()
        key[c] = (v, kind(c))
    return key
TOK = re.compile(r'^(\d{4})((?:\+[FL]|-[FL]\d|=\d{4}|\?)*)$')
def parse(tok):
    m = TOK.match(tok)
    if not m: raise ValueError(tok)
    code = int(m.group(1)); mods = re.findall(r'\+[FL]|-[FL]\d|=\d{4}|\?', m.group(2))
    for x in mods:
        if x.startswith('='): code = int(x[1:])
    return code, [x for x in mods if not x.startswith('=') and x != '?']
def apply(val, mods):
    for x in mods:
        if x == '+F': val = val[0] + val
        elif x == '+L': val = val + val[-1]
        elif x.startswith('-F'): val = val[int(x[2:]):]
        elif x.startswith('-L'): val = val[:len(val) - int(x[2:])]
    return val
def tokens(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'): continue
        out += line.split()
    return out
def decode(toks, key):
    items = []
    for t in toks:
        c, mods = parse(t)
        if c not in key: items.append(('unk', '‹%d›' % c)); continue
        v, k = key[c]
        if k == 'syl': v = apply(v, mods)
        items.append((k, v))
    return items
if __name__ == '__main__':
    import sys
    key = load_key(sys.argv[1]); out = []
    for k, v in decode(tokens(sys.argv[2]), key):
        out.append(v.lower() if k == 'syl' else ('[%s]' % v if k in ('name', 'num') else ('' if k == 'null' else v)))
    print('·'.join(out))
