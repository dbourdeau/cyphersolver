# one disk of 38 numbers (1..21 rising, then 38..22 falling); the letters stand at fixed steps after "a"; heading "clave N" puts N three steps before "a"
import re,sys
RING=list(range(1,22))+list(range(38,21,-1))
POS={0:'a',1:'b',2:'c',4:'d',5:'e',6:'f',7:'g',9:'h',10:'i',12:'j',14:'l',16:'L',17:'m',18:'n',21:'~',22:'o',23:'p',24:'q',26:'r',27:'s',29:'t',30:'u',31:'v',36:'y',37:'z'}
def dec(clave,x):
    if x not in RING:return '#'
    return POS.get((RING.index(x)-RING.index(clave)-3)%38,'.')
def text(f,clave):
    s=' '.join(l for l in open(f) if l[0]!='#')
    bad=sum(dec(clave,int(x)) in '.#' for x in re.findall(r'\d+',s))
    return re.sub(r'\d+ ?',lambda z:dec(clave,int(z.group())),s).strip(),bad
if __name__=='__main__':
    for f,c in (('im162',25),('im185',10),('f6695_im564',16),('f8662_im924',18)):
        t,b=text(f+'.txt',c);print('##',f,'clave',c,'numbers without a letter:',b);print(t)
