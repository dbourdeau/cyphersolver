import re,sys,difflib,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lire(L,v):
    R=[];pg=''
    for l in open(f'{D}/copies/{L}/v{v}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('@'):pg=l[1:].strip();continue
        if '|' not in l:continue
        c,g=l.rsplit('|',1);g=g.split()
        if g:R.append((pg,c.strip(),g))
    return R
if __name__=='__main__':
    T=[0,0]
    for v in '090 091 076 077 081 082 087 088 092 100 101 102 106 107 121 125 042 070 071 138 154 211'.split():
        a=lire('A',v);b=lire('B',v)
        x=[g.strip('?~') for r in a for g in r[2]];y=[g.strip('?~') for r in b for g in r[2]]
        n=sum(m.size for m in difflib.SequenceMatcher(None,x,y,False).get_matching_blocks())
        T[0]+=n;T[1]+=max(len(x),len(y));ecart=[(p,q) for p,q in zip(x,y) if p!=q] if len(x)==len(y) else 'long.'
        print(v,len(a),len(b),len(x),len(y),n,'%.3f'%(n/max(len(x),len(y))),ecart[:12])
    print(T,T[0]/T[1])
