"""divchk.py OWN.tsv : div/all.txt must give back every sign's value in order; words with their sign numbers"""
import sys,re
sys.argv,own=[sys.argv[0],sys.argv[1]],sys.argv[1]
from seg import toks,val
def words(line):
    """-> list of (typed, meant) ; '|' dropped"""
    W=[]; line=re.sub(r'<[^>]*>',lambda m:m[0].replace(' ','~').replace('/','÷'),line)
    for w in line.split():
        if w=='|': continue
        a,_,b=w.partition('/'); W.append((a.replace('~',' ').replace('÷','/'),b.replace('~',' ')))
    return W
def units(s):
    return [u for u in re.findall(r'<[^>]*>|[^,]',s)]
def signs(k):
    o=[]
    for w,t in toks(k):
        if t[0]=='"': continue
        s,v=val(t)
        o.append((w,s,v))
    return o
def sval(s,v):
    if v is None: return [f'<?{s}>']
    if s.isdigit() and int(s)<=200 and len(v)<=2: return list(v)
    return [f'<{v}>']
def align(k,line):
    S=signs(k); i=0; out=[]
    flat=[(n,u) for n,(w,s,v) in enumerate(S) for u in sval(s,v)]
    for typed,meant in words(line):
        idx=[]
        for u in units(typed):
            if i>=len(flat) or flat[i][1]!=u:
                raise SystemExit(f'{k}: at "{typed}" want {u} have {flat[i:i+6]} {S[flat[i][0]][0] if i<len(flat) else ""}')
            if flat[i][0] not in idx: idx.append(flat[i][0])
            i+=1
        out.append((typed,meant,idx))
    if i!=len(flat): raise SystemExit(f'{k}: {len(flat)-i} left: {flat[i:i+8]}')
    return S,out
if __name__=='__main__':
    for l in open('div/all.txt',encoding='utf-8'):
        if l[0]=='#': continue
        k,_,x=l.partition(' ')
        try: S,o=align(k,x); print(k,len(S),'signs',len(o),'words')
        except SystemExit as e: print('!!',e)
