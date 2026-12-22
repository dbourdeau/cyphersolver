import re,json,difflib
def load(fs):
    d={}
    for f in fs:
        cur=None
        for l in open(f):
            m=re.match(r'#+\s*(\d{3})',l)
            if m:cur=m[1];d[cur]=[];continue
            if cur:d[cur].append(l.rstrip())
    return d
A=load(['passeA-lot%d.txt'%i for i in(1,2,3,4)]);B=load(['passeB-lot12.txt','passeB-lot34.txt'])
def ga(ls):
    o=[];on=False
    for l in ls:
        if re.match(r'\W*GROUPS',l):on=True;l=l.split(':',1)[-1]
        elif re.match(r'\W*(CLEAR|DOUBTS|HEADER|LINES)',l):on=False
        if on:o+=re.findall(r'(?<![\d?])[\d?]{4}(?![\d?])',l)
    return o
def gb(ls):
    o=[]
    for l in ls:
        if re.match(r'\W*DOUBTS',l):break
        o+=re.findall(r'(?<![\d?])[\d?]{4,5}(?![\d?])',l)
    return o
if __name__=='__main__':
    H={'360','373','325','324'};T=S=0
    for v in sorted(B):
        a,b=ga(A[v]),gb(B[v]);sm=difflib.SequenceMatcher(None,a,b,autojunk=False);s=sum(x.size for x in sm.get_matching_blocks());T+=max(len(a),len(b));S+=s
        print(v,len(a),len(b),s,'(réservée)' if v in H else [(i1,a[i1:i2],b[j1:j2]) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal'])
    print(S,T,S/T)
