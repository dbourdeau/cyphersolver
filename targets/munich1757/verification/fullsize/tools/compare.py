import re,sys,difflib
def load(p):
    d={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n'); m=re.match(r'\[(\d{3}[LR])-(\d+)\]',l)
        if m: cur=(m[1],int(m[2])); d[cur]={'G':'','C':''}; continue
        if cur and l[:2] in('G:','C:'): d[cur][l[0]]=l[2:].strip()
    return d
def nums(c):
    while re.search(r'\{[^{}]*\}|<[^<>]*>|\[[^\[\]]*\]',c): c=re.sub(r'\{[^{}]*\}|<[^<>]*>|\[[^\[\]]*\]',' ',c)
    return [n.rstrip('~') for n in re.findall(r'[\d?]*\d[\d?]*~?',c)]
def flat(d,h): return [(n,k) for k in sorted(d) if k[0]==h for n in nums(d[k]['C'])]
if __name__=='__main__':
    a,b=load(sys.argv[1]),load(sys.argv[2]); T=E=0
    for h in sorted({k[0] for k in a}|{k[0] for k in b}):
        A,B=flat(a,h),flat(b,h); x=[n for n,_ in A]; y=[n for n,_ in B]; e=0
        for op,i,j,k,l in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
            if op=='equal': e+=j-i
            else: print('  ',h,A[i][1] if i<len(A) else '',x[i:j],'|',B[k][1] if k<len(B) else '',y[k:l])
        print(h,len(x),len(y),e); T+=max(len(x),len(y)); E+=e
    print('total',T,'agree',E,round(E/T,4))
