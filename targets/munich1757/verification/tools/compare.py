import re,sys,difflib
def load(p):
    d={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        m=re.match(r'\[(\d{3}[LR])(?:-(\d+))?\]',l)
        if m: cur=(m[1],int(m[2] or 0)); d.setdefault(cur,{'G':'','C':''}); continue
        if cur and l[:2] in('G:','C:'): d[cur][l[0]]+=l[2:].strip()
    return d
def nums(c):
    c=re.sub(r'\{[^}]*\}|<[^>]*>|\[[^\]]*\]',' ',c)
    return re.findall(r'[\d?]*\d[\d?]*~?|\?+~?',c)
if __name__=='__main__':
    a,b=load(sys.argv[1]),load(sys.argv[2]); tot=eq=0
    for h in sorted({k[0] for k in a}|{k[0] for k in b}):
        x=[n.rstrip('~') for k in sorted(a) if k[0]==h for n in nums(a[k]['C'])]
        y=[n.rstrip('~') for k in sorted(b) if k[0]==h for n in nums(b[k]['C'])]
        m=sum(t.size for t in difflib.SequenceMatcher(None,x,y,False).get_matching_blocks())
        print(h,len(x),len(y),m); tot+=max(len(x),len(y)); eq+=m
    print('total',tot,'agree',eq,round(eq/tot,3))
