import re,unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() and c.isascii())
def key(path,extra=None):
    K={}
    for l in open(path,encoding='utf8'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='E': K[p[1]]=norm(p[2])
    if extra: K.update(extra)
    return K
def load(path):
    """[cote] / lines: two-figure groups, {clear words}, '?' after a doubtful group, ?? unreadable"""
    d={};c=None
    for l in open(path,encoding='utf8'):
        l=l.strip()
        m=re.match(r'\[(?:DCXXI\.)?([\d.]+)\]$',l)
        if m: c=m.group(1); d[c]=[]; continue
        if not c or not l or l.startswith('#'): continue
        for t in re.findall(r'\{[^}]*\}|\S+',l):
            if t[0]=='{': d[c].append(('T',t[1:-1]))
            else:
                if not re.fullmatch(r'[\d?]{2}\??',t): raise SystemExit(f'bad token {c}: {t!r}')
                d[c].append(('G',t))
    return d
def groups(seq): return [t for k,t in seq if k=='G']
def decode(seq,K):
    o=''
    for k,t in seq:
        if k=='T': o+='|'
        else: o+=K.get(t,'#') if not t.endswith('?') else '#'
    return o
