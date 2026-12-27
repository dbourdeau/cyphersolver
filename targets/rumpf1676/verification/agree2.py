import re
from agree import align
def load(p):
    r=[]
    for l in open(p,encoding='utf-8'):
        l=l.strip();m=re.match(r'(L\d+\w*):',l)
        if m:
            s=re.sub(r'\{[^}]*\}|\[struck[^\]]*\]',' ',l[m.end():])
            for t in s.split():
                x=re.findall(r'\d+',t)
                if x: r.append((x[0],m[1]))
    return r
if __name__=='__main__':
    for v in 'v10 v13 v17 v24 v20a v20b v03 v33L v33R'.split():
        a,b=load(f'copies/C_{v}.txt'),load(f'copies/D_{v}.txt');o=align(a,b)
        d=[(i+1,x,y) for i,(x,y) in enumerate(o) if not(x and y and x[0]==y[0])]
        print(v,len(a),len(b),'agree %.3f'%(1-len(d)/max(len(a),len(b))),d)
