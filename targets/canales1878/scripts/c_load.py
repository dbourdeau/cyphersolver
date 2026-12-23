import re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if 'a'<=c<='z' or c=='ñ')
def load(path):
    """renvoie liste de tokens: ('n','12') chiffré ou ('w','mot') clair"""
    out=[]
    for line in open(path,encoding='utf-8'):
        if line.startswith('#') or ':' not in line: continue
        body=line.split(':',1)[1]
        for t in body.split():
            t=t.strip('_')
            if re.fullmatch(r'\d+\??|\?\?',t): out.append(('n',t))
            elif t in ('=',':',';','.',','): continue
            else: out.append(('w',t))
    return out
def runs(toks):
    R=[];cur=[]
    for k,t in toks:
        if k=='n': cur.append(t)
        else:
            if cur: R.append(cur); cur=[]
    if cur: R.append(cur)
    return R
