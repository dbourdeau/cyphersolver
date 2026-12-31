"""Align pass 1 and pass 2 token by token, WITHOUT any decoding; list the spots a third blind copyist must settle. python3 -I -B diff.py <outdir>"""
import re,sys,pathlib,difflib
H=pathlib.Path(__file__).resolve().parent.parent
def load(f):
    d={}
    for l in open(f,encoding='utf-8'):
        if '\t' in l:
            a,b=l.rstrip('\n').split('\t',1); b=re.sub(r'<[^>]*>','<>',b).replace('<>',' <> ')
            d[a]=[x for x in b.split() if x!='/']
    return d
ORD="*:',^;=~°"
def seven(t):
    m=re.match(r"^[yj]([*:'^,;=~]*)$",t); return "7"+m[1] if m else t
def key(t):
    u=seven(t.replace("?","")); u="Δ"+u[1:] if re.fullmatch(r"a[*:',^;=~°]*",u) else u; m=re.match(r"^(\d+|[A-Za-zΔ{ℓ]+?)([*:',^;=~°]*)([+.@e|]{0,2})([*:',^;=~°]*)$",u)
    return m[1]+m[3]+''.join(sorted(m[2]+m[4],key=ORD.index)) if m else u
def flag(ts,i):
    "tight pairs that may be one number (numbers up to 99 exist): bare digit(s) followed by a digit, or by o / 6"
    if i+1>=len(ts): return False
    a,b=ts[i].replace('?',''),ts[i+1].replace('?','')
    return bool((re.fullmatch(r'\d',a) and re.match(r'^\d(?!\d)',b)) or (re.fullmatch(r'\d+',a) and re.match(r"^6(?![+.e|@\d])",b)) or (a=='6' and b[0]=='o'))
def spots(L_,p):
    A,B=load(H/f'copies/{L_}A/{p}.txt'),load(H/f'copies/{L_}B/{p}.txt'); out=[]; n=eq=0
    assert list(A)==list(B),(p,list(A)[-1],list(B)[-1])
    for L in A:
        a,b=A[L],B[L]; sm=difflib.SequenceMatcher(None,[key(x) for x in a],[key(x) for x in b],False); seg=[]
        for op,i,j,k,l in sm.get_opcodes():
            if op=='equal':
                x=i
                while x<j:
                    if x+1<j and flag(a,x): seg.append(['F',a[x:x+2],b[k+x-i:k+x-i+2]]); x+=2
                    elif '?' in a[x] and '?' in b[k+x-i]: seg.append(['Q',a[x:x+1],b[k+x-i:k+x-i+1]]); x+=1
                    else: seg.append(['=',[key(a[x])],None]); eq+=1; x+=1
            else: seg.append(['D',a[i:j],b[k:l]])
        n+=max(len(a),len(b)); out.append((L,a,b,seg))
    return out,n,eq
PG={'171':'abc','172':'abc','158':'ab'}
if __name__=='__main__':
    for L_ in PG:
        o=[f'# Letter {L_}: spots to settle. 1 = first copy, 2 = second copy. "~~" = neighbours, for finding the place.']; N=E_=k=0
        for p in PG[L_]:
            s,n,eq=spots(L_,p); N+=n; E_+=eq
            for L,a,b,seg in s:
                for i,x in enumerate(seg):
                    if x[0]=='=': continue
                    k+=1; pre=' '.join(' '.join(y[1]) for y in seg[max(0,i-3):i]); nx=' '.join(' '.join(y[1]) for y in seg[i+1:i+4])
                    o.append(f"{L_}-{k:03d}\t{p} {L}\t~~ {pre} ~~ [1: {' '.join(x[1]) or '(nothing)'} | 2: {' '.join(x[2]) or '(nothing)'}] ~~ {nx} ~~" + ('  (one number or two signs?)' if x[0]=='F' else ''))
        q=H/f'arb/{L_}/spots.txt'; assert not q.exists(); q.write_text('\n'.join(o)+'\n',encoding='utf-8'); print(L_,'tokens',N,'agreed',E_,f'{int(1000*E_/N)/10} %','spots',k)
