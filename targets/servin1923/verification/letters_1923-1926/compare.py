import re,sys,difflib
def load(f):
    d={};c=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        m=re.match(r'\[([\d.]+)\]',l)
        if m: c=m.group(1); d[c]=[]; continue
        if not c or l.startswith('#') or not l.strip(): continue
        m=re.match(r'L(\d+)[^:]*:',l); ln=m.group(1) if m else '?'; b=l[m.end():] if m else l
        b=re.sub(r'\{x:[^}]*\}','',b); b=re.sub(r'"[^"]*"',' ',b); b=b.split('#')[0]
        for g in re.findall(r'[\d?]+',b): d[c].append((ln,g))
    return d
if __name__=='__main__':
    A,B=load(sys.argv[1]),load(sys.argv[2]); n=0
    for k in A:
        a=[g for _,g in A[k]]; b=[g for _,g in B.get(k,[])]; sa=[x.rstrip('?') for x in a]; sb=[x.rstrip('?') for x in b]
        for t,i,j,p,q in difflib.SequenceMatcher(None,sa,sb,False).get_opcodes():
            if t!='equal': n+=max(j-i,q-p); print(k,'A L'+(A[k][min(i,len(a)-1)][0]),a[max(0,i-2):i],a[i:j],a[j:j+2],'| B',b[p:q])
    print('desaccords',n)
