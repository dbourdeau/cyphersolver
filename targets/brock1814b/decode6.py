"""decode4.py extended for the six pages: '~' (diaeresis written above the group: first o -> ø, else first a -> æ, else u -> y-umlaut kept),
an overlay of key corrections (code<TAB>value<TAB>reason), and line-by-line output. decode4.py (frozen) is imported unchanged."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
def load(p):
    s = importlib.util.spec_from_file_location('decode4', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def umlaut(v):
    for a, b in (('o', 'ø'), ('O', 'Ø'), ('a', 'æ'), ('A', 'Æ'), ('u', 'ü'), ('U', 'Ü')):
        if a in v: return v.replace(a, b, 1)
    return v
def run(d4, keyp, corr, files):
    key = d4.load_key(keyp)
    if corr:
        for l in open(corr, encoding='utf-8'):
            if l.startswith('#') or not l.strip() or l.startswith('code'): continue
            p = l.rstrip('\n').split('\t')
            if p[2] == 'yes': key[int(p[0])] = (p[1].split(',')[0].rstrip('?').strip(), d4.kind(int(p[0])))
    out = []
    for f in files:
        for l in open(f, encoding='utf-8'):
            l = l.rstrip('\n')
            if l.startswith('#'): out.append(l); continue
            r = []
            for t in l.split():
                um = '~' in t; c, mods = d4.parse(t.replace('~', ''))
                if c not in key: r.append(t + '=?'); continue
                v, k = key[c]
                if k == 'syl':
                    v = d4.apply(v, mods); v = umlaut(v).lower() if um else v.lower()
                elif k == 'null': v = ''
                elif k in ('name', 'num'): v = '[%s]' % v
                r.append(t + '=' + v)
            out.append(' '.join(r))
    return out
if __name__ == '__main__':
    d4p, keyp, corr = sys.argv[1:4]
    print('\n'.join(run(load(d4p), keyp, None if corr == '-' else corr, sys.argv[4:])))
