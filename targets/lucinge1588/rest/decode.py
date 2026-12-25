"""Applies the frozen key to the neutral-label transcriptions. usage: decode.py page.txt..."""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__))
def key(p=None):
    p=p or next(x for x in (H+'/key.tsv',H+'/../protocole/cle_gelee.tsv') if os.path.exists(x))
    return dict(l.rstrip('\n').split('\t')[:2] for l in open(p) if '\t' in l and not l.startswith('sign'))
def lines(f):
    for l in open(f,encoding='utf-8'):
        m=re.match(r'\s*(L\d+|M\d*):\s?(.*)',l)
        if m:
            yield m.group(1),re.findall(r'<[^>]*>|\S+',m.group(2))
def dec(toks,k):
    o=[]
    for t in toks:
        if t.startswith('<'): o.append(' '+t+' '); continue
        b=t.rstrip('?') or '?'
        if re.match(r'n\d',b): o.append(' ['+b[1:].rstrip('.')+'] ')
        elif b in k:
            v=k[b]; o.append('' if v=='NULL' else v)
        elif b in '()': o.append(b)
        else: o.append('·')
    return ''.join(o)
if __name__=='__main__':
    k=key()
    for f in sys.argv[1:]:
        print('##',os.path.basename(f))
        for n,t in lines(f): print(n,dec(t,k))
