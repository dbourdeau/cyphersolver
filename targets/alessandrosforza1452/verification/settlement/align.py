"""Align the two blind decodes (frozen key values) and list the difference blocks. usage: python3 align.py"""
import sys, difflib, os, re
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','freeze')
sys.path.insert(0,F)
from decode import load_values, load_catalogue, load_letter, decode
V=load_values(os.path.join(F,'VALUES.tsv'))
def seq(X):
    cat=load_catalogue(os.path.join(F,f'key_catalogue_{X}.tsv'),V)
    out=[]
    for ln in open(os.path.join(F,f'letter_{X}.txt')).read().splitlines():
        if not ln.startswith('L'): continue
        L=ln.split(':')[0]
        body=re.sub(r'<clear>.*?</clear>',' #CLEAR# ',ln.split(':',1)[1])
        toks=[t for t in body.split() if t!='/']
        for t,k,v in decode(toks,cat,V): out.append((L,t,v if k in 'V' else {'N':'·','M':'['+v+']','H':'_','C':'|'}[k]))
    return out
b=seq('F'); c=seq('G')
sm=difflib.SequenceMatcher(None,[x[2] for x in b],[x[2] for x in c],autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal': print('=', ' '.join(x[2] for x in b[i1:i2]))
    else: print('*', op, b[i1][0] if i1<len(b) else '', 'B:', ' '.join(f'{x[1]}={x[2]}' for x in b[i1:i2]), '|| C:', ' '.join(f'{x[1]}={x[2]}' for x in c[j1:j2]))
