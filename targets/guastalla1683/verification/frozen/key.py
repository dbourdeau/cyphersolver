"""Builds the key from the pair D/0040 - D/0041 only, then completes the regular rows of five.
att = value attested in the pair; grid = supplied by the row pattern only (not attested in the pair)."""
import re
HEAD={30:'b',35:'c',40:'f',45:'d',50:'g',55:'h',60:'l',65:'m',70:'n',75:'p',80:'qu',85:'r',90:'s',95:'t',100:'v',105:'z'}
grid={}
for s,c in HEAD.items():
    for i,v in enumerate('aeiou'): grid[s+i]=c+v
single={1:'a',2:'e',3:'i',4:'o',5:'u',6:'a',7:'b',8:'c',9:'d',10:'e',11:'f',12:'g',13:'h',14:'i',15:'l',16:'m',17:'n',18:'o',19:'p',20:'q',21:'r',22:'s',23:'t',24:'u',25:'x',26:'z'}
# code words, from the pair only
code={145:'conde',152:'casale',155:'duque',170:'francia',184:'emperatrizleonora',194:'marques',197:'mantoa',208:'principe',212:'quando',228:'ve',229:'vexc',230:'sr'}
KEY={**single,**grid,**code}
def toks(path):
    out=[]
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        out.append([t for t in l.split()])
    return out
def num(t):
    t=t.strip("()'?")
    return int(t) if t.isdigit() else None
def dec(t,K=KEY):
    if t.endswith('x') or t=='/': return ''
    n=num(t)
    if n is None: return '['+t+']'
    return K.get(n,'[%d]'%n)
if __name__=='__main__':
    import sys
    for l in toks(sys.argv[1]): print(' '.join(dec(t) for t in l))
