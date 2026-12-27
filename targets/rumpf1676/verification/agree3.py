import re
from agree import align
def load(p):
    r=[];sec=''
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('##'): sec=l[2:].strip().split()[0]
        m=re.match(r'(L\d+):',l)
        if m and sec!='v16M':
            i=0
            for t in re.sub(r'\{[^}]*\}|\[struck[^\]]*\]',' ',l[m.end():]).split():
                x=re.findall(r'\d+',t)
                if x: i+=1; r.append((x[0],sec+m[1]+':'+str(i)))
    return r
if __name__=='__main__':
    a,b=load('copies/E_v16.txt'),load('copies/F_v16.txt');o=align(a,b);d=[(x,y) for x,y in o if not(x and y and x[0]==y[0])]
    print(len(a),len(b),'agree %.3f'%(1-len(d)/max(len(a),len(b))),d)
