"""monterrey1674, 26 Dec 2026: the test of verification/PREDICTION_1674.md and its addendum. The blind readers named shapes only.
Part 1: readers F1 and F2 on the translated pages 257R, 290R, 302R (places where both name the same shape).
Part 2: reader V2 on the further translated pages 198R, 199L, 277R, 266R, 267L, 294R, 338R, 291L (every g, f, t, 47/97, 94/99 with
its neighbours; the last column says loop or spur, the form of the tail). The value at each place is the one the realignment to the
translation gives (key_build/v6/places_v6.tsv). The lines "g bar loop" and "g bar spur" show the correction to the prediction: the
form of the tail, not the place of the bar, tells me from ta.
Usage (from the target folder): python3 -I scripts/test_signs.py"""
import collections, difflib, re, sys
R = 'transcription/reread_2026-12-26/'
tr = collections.defaultdict(list)   # translated control pages: page -> (line, position, sign in the old transcription, value the translation gives)
for l in open('key_build/v6/places_v6.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] != 'token' and f[4]: tr[f[4]].append((int(re.match(r'\d+', f[5])[0]), int(f[6]), f[0].replace('sg_', '#'), f[1]))
print('PART 1')
def rd(p):
    D=collections.defaultdict(list)
    for l in open(p):
        f=l.rstrip('\n').split('\t')
        if len(f)>=3: D[f[0]]+= [x for x in re.sub(r'\{[^}]*\}|\[[^\]]*\]',' ',f[2]).split()]
    return D
def base(t):
    t=t.replace('?','').split('|')[0]
    return re.sub(r'^(~?)gP$','g',re.sub(r'^g[TB]$','~g',re.sub(r'^f[SL]\d?$','f',re.sub(r'^t[12]\.$','t^',re.sub(r'^t[12]H?$','t',t)))))
pred={'94':'co','99':'fo','54':'d','59':'o','47':'que','97':'fe','14':'ro','19':'so','46':'qua','96':'fa','48':'qui','98':'fi','92':'ce','~42':'el','91':'ca','~41':'al','gP':'a','gT':'me','gB':'ta','fS1':'ti','fL2':'ma','t2':'to','t1.':'mo','t1H':'pa'}
def named(p):
    D=rd(p); out={}
    for k in('257R','290R','302R'):
        a=sorted(tr[k]); b=D[k]
        A=[x[2].replace('9','4') for x in a]; B=[base(x).replace('9','4') for x in b]
        for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
            for h in range(m.size): out[(k,)+a[m.a+h][:2]]=(b[m.b+h],a[m.a+h][2],a[m.a+h][3])
    return out
rs=[named(R+p) for p in ('F1.tsv','F2.tsv')]
C=collections.defaultdict(collections.Counter)
for key in rs[0]:
    if all(key in r for r in rs):
        n={r[key][0].replace('?','') for r in rs}
        if len(n)==1: C[n.pop()][rs[0][key][2]]+=1
print('matched',[len(r) for r in rs])
for s,v in pred.items():
    n=sum(C[s].values()); ok=sum(c for x,c in C[s].items() if x.startswith(v) or (v=='al' and x=='al')); print(s,v,f'{ok}/{n}',dict(C[s].most_common(5)))
print('other g/f/t:',{s:dict(C[s].most_common(4)) for s in C if re.match(r'^[gft]',s) and s not in pred})
print('PART 2')
def cl(t):   # coarse class
    t=t.replace('?','').split('|')[0].replace('bar','').strip('_~')
    if t[:1]=='g' or t=='q': return 'g'
    if t[:1]=='f' and t[:2]!='fT': return 'f'
    if t[:1]=='t' or t[:2]=='fT' or t in('#tl','#sbar','c1'): return 't'
    return t.replace('9','4')
def ctx(s): return [cl(x) for x in s.split()]
V=collections.defaultdict(list)
for l in open(R+'V2.tsv'):
    f=l.rstrip('\n').split('\t')
    if len(f)>=5: V[f[0]].append((f[1],ctx(f[2]),f[3],ctx(f[4]),f[6] if len(f)>6 else (f[5] if len(f)>5 else '')))
C=collections.defaultdict(collections.Counter); used=0
for k,rows in V.items():
    T=sorted(tr[k]); tc=[cl(x[2]) for x in T]; pos=0; n=len(T)
    # monotone DP: rows -> positions
    best=[(0,None)]*(n+1); back=[]
    S=[0]*(n+1)
    for r in rows:
        c=cl(r[2]); N=[-1e9]*(n+1); B=[None]*(n+1); m=-1e9; mi=None
        for j in range(n):
            if S[j]>m: m=S[j]; mi=j
            if tc[j]==c:
                s=1+sum(j-h>=0 and tc[j-h]==x for h,x in enumerate(reversed(r[1]),1))+sum(j+h<n and tc[j+h]==x for h,x in enumerate(r[3],1))
                if s>=2: N[j+1]=m+s; B[j+1]=mi
        # allow skipping the row
        for j in range(n+1):
            if S[j]>N[j]: N[j]=S[j]; B[j]=('skip',j)
        back.append(B); S=N
    j=max(range(n+1),key=lambda x:S[x])
    for r,B in zip(reversed(rows),reversed(back)):
        b=B[j]
        if isinstance(b,tuple): continue
        if b is None: break
        nm=r[2].replace('?',''); 
        if nm[:1]=='g': nm=('g bar ' if re.search('T|B',nm) and not nm.startswith('gP') else 'g nobar ')+r[4]
        C[nm+(' ?' if '?' in r[2] else '')][T[j-1][3]]+=1; used+=1; j=b
print('matched',used,'of',sum(map(len,V.values())))
for s,d in sorted(C.items(),key=lambda x:-sum(x[1].values())): print(f'{s:16}',sum(d.values()),dict(d.most_common(6)))
