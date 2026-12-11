import sys,re; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dec3 import look
def conv(g):
    g=g.replace('^','').replace('?','')
    m=re.match(r'^(.*)_(\d)$',g)
    return m.group(1)+'_'+chr(96+int(m.group(2))) if m else g
def items(f,n=120):
    out=[]
    for l in open(f):
        if not l[0] in "st": continue
        lab=l.split()[0]
        for t in re.findall(r'\{[^}]*\}|\S+',l[len(lab):]):
            if t.startswith('{'): out.append((lab,None,t)); continue
            if sum(1 for x in out if x[1] is not None)>=n: break
            out.append((lab,len([x for x in out if x[0]==lab and x[1] is not None])+1,t))
    return out
if __name__=='__main__':
    for lab,i,t in items(sys.argv[1]):
        if i is None: print(lab,'CLEAR',t); continue
        k,v,s=look(conv(t)); print(f'{lab}\t{i}\t{t}\t{v}\t{s}')
