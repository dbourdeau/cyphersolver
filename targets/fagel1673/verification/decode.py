import sys; sys.path.insert(0,'.')
from parse import toks
IND={'33','37','38','39','43'}
def load(p='key_frozen.tsv'):
    K={}
    for l in open(p).read().split('\n')[1:]:
        if l: i,n,c,b=l.split('\t'); K[(i,n)]=c
    return K
def words(f):
    """words split at ; and : and wherever clear text interrupts the cipher; struck numbers dropped"""
    import re
    ws=[];cur=[];loc=None;inb=False;k=False
    def flush():
        nonlocal cur
        if cur: ws.append((loc,cur)); cur=[]
    for l in open(f):
        if l.startswith('#') or '|' not in l: continue
        i,t=l.rstrip('\n').split('|',1)
        for m in re.finditer(r"~~|\{|\}|\d+|[;:]|[A-Za-z]+",t):
            x=m.group()
            if x=='{': inb=True
            elif x=='}': inb=False
            elif x=='~~': k=not k
            elif k: pass
            elif not inb:
                if x.isalpha(): flush()
            elif x in ';:': flush()
            elif x.isdigit():
                if not cur: loc=i
                cur.append(x)
    flush(); return ws
def split_ind(ws):
    """indicator opens a new word; returns (loc, indicator, numbers)"""
    out=[];ind=None
    for loc,w in ws:
        c=[]
        for n in w:
            if n in IND:
                if c: out.append((loc,ind,c)); c=[]
                ind=n
            elif len(n)>2 or n=='82':
                if c: out.append((loc,ind,c)); c=[]
                out.append((loc,None,[n]))
            else: c.append(n)
        if c: out.append((loc,ind,c))
    return out
def dec(K,ind,w): return ''.join(K.get((ind,n),'?') for n in w)
if __name__=='__main__':
    K=load()
    last=None
    for loc,ind,w in split_ind(words(sys.argv[1])):
        if loc!=last: print(f'\n{loc}: ',end=''); last=loc
        print('<'+w[0]+'>' if ind is None else dec(K,ind,w)+f'[{ind}]',end=' ')
    print()
