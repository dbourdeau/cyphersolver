#!/usr/bin/env python3
"""Mechanical decode of the sign files with key.tsv (or a draft). Python 3, no dependency."""
import re,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z#]','',s.replace('j','i').replace('v','u'))
def load_key(p):
    k={}
    for l in open(p,encoding='utf-8'):
        f=l.rstrip('\n').split('\t') if '\t' in l else l.rstrip('\n').split('|')
        if len(f)>=3 and f[0]!='sign': k[f[0]]=f[1]
    return k
def load_signs(p):
    for l in open(p,encoding='utf-8'):
        if ' | ' in l and not l.startswith('#'):
            r,t=l.rstrip('\n').split(' | ',1)
            yield r,[x for x in re.findall(r'\{[^}]*\}|\S+',t)]
def decode(rows,key):
    """returns [(line, [(value,kind)])] ; state crosses line ends"""
    out=[]; flat=[]; opened=None
    for r,t in rows:
        cur=[]; out.append((r,cur))
        for s in t:
            if s[0]=='{': cur.append([s,'clear']); flat.append(cur[-1]); continue
            v=key.get(s,'#')
            if v=='*repeat': p=[x for x in flat if x[1] in('v','x')]; v=p[-1][0] if p else '#'
            elif v=='*cancel':
                p=[x for x in flat if x[1]=='v']
                if p: p[-1][1]='x'
                continue
            elif v=='*open': opened=len(flat); continue
            elif v=='*close':
                for x in flat[opened if opened is not None else len(flat):]:
                    if x[1]=='v': x[1]='x'
                opened=None; continue
            elif v=='*null': continue
            cur.append([v,'v']); flat.append(cur[-1])
    return out
def text(o,cancelled=False,clear=True):
    for r,c in o:
        yield r,' '.join(v if k!='x' else '('+v+')' for v,k in c if (k=='v') or (k=='x' and cancelled) or (k=='clear' and clear))
if __name__=='__main__':
    k=load_key(sys.argv[1]); 
    for r,t in text(decode(list(load_signs(sys.argv[2])),k),True): print(r,'|',t)
