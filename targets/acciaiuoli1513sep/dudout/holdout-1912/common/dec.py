"""Décode une transcription GC 29.79 (jetons forme^exposant) avec key.tsv (K1) + un fichier DELTA.
usage: python3 -I dec.py key.tsv delta.tsv transcription.txt [--tokens]"""
import sys
V={'1':'u','2':'o','3':'i','4':'e','5':'a'}
def load(p):
    k={}
    for l in open(p,encoding='utf8'):
        if l.strip() and not l.startswith('#'):
            f=l.rstrip('\n').split('\t')
            k.setdefault(f[0],{})[f[1]]=f[2]
    return k
def merge(a,b):
    for kind,d in b.items(): a.setdefault(kind,{}).update(d)
    return a
def val(tok,k):
    if tok.startswith('{'):
        tok=tok[1:].split('}')[0].split('/')[0]
    if tok in ('[del]',): return ''
    if tok.isdigit() and len(tok)>1: return '#'+tok
    if tok.startswith('.') and tok.endswith('.'): return '#'+tok.strip('.')
    w=k.get('word',{})
    if tok in w: return w[tok].replace(' ','')
    if '^' in tok:
        b,s=tok.split('^',1)
        if b in ('ß','ϕ','O') and b in k.get('bare',{}): return k['bare'][b]
        if b in k.get('base',{}) and s in V: return k['base'][b]+V[s]
        return None
    return k.get('bare',{}).get(tok)
if __name__=='__main__':
    k=merge(load(sys.argv[1]),load(sys.argv[2]))
    for l in open(sys.argv[3],encoding='utf8'):
        if not l.strip() or l.startswith('#'): continue
        lab,*t=l.split()
        out=[]
        for x in t:
            v=val(x,k); out.append('?' if v is None else v)
        if '--tokens' in sys.argv:
            print(lab,' '.join(f'{a}={b}' for a,b in zip(t,out)))
        else: print(lab,' '.join(out))
