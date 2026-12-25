"""compare_clerk.py SIGNS CLEAR KEY_CODES SIGN_TABLE ALIGNE [CLEAR_FIRST-LAST] : the sign table, unchanged, against a clear text of the same letter.
SIGNS: transcription by form. CLEAR: lines `nn words` (R9613_decifrado_f206.txt). See PREREG-R9614.md. One run; nothing here edits a value."""
import sys,re,random,subprocess,unicodedata,collections
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(x for x in s if unicodedata.category(x)!='Mn')
    return re.sub('[^a-z]','',s.replace('u','v').replace('j','i').replace('y','i'))
SG,CL,KC,ST,AL=sys.argv[1:6]
K={};DEC=set()
for l in open(KC,encoding='utf-8').read().splitlines()[1:]:
    if '\t' in l:
        a,v=l.split('\t',1); a=a.rstrip('?'); K[a]=norm(re.sub(r'\s*\[.*$','',v).split('/')[0])
        if '[dec2026' in v: DEC.add(a)
B={f[0]:f[1] for f in (l.split('\t') for l in open(ST,encoding='utf-8').read().splitlines()[1:])}
REPO={'n':'a','Zt':'a','bb':'b','b':'b','z':'c','hk':'e','gl':'r','g9':'y','ql':'l','qp':'s','qq':'s','P':'f','a0':'p','tt':'p','#':'o','ai':'i','&':'n','t4':'n','m':'v','m0':'h','Y0':'s','20':'s','L0':'t','OO':'g','oo':'d','3':'d','dd':'d','cf':'a','B=':'m','X':'h','o':'x','A':'z','qu':'v','Bz':'m','gq':'r','iT':'r','xl':'m','e9':'c'}
FAM=[('Y0','20','L0'),('gl','g9','gq'),('ql','qp','qq'),('OO','oo','xl','xc','X'),('m','m0'),('3','dd','e9','z','Zt'),('B=','Bz','P'),('bb','b'),('a0','ai','cf')]
NAMES={norm(x) for x in 'Italia Inglaterra Francia Cremona Carmona Escut Turin Andrea Gritti Rodas Constantinoble Napoles Mantua Verona Prospero Venecia España Pregay Mossen'.split()}
NULL={'ll','dt','#o'}
# clear text
W=[];txt=''
for l in open(CL,encoding='utf-8'):
    if not re.match(r'\d+ ',l): continue
    if len(sys.argv)>6:
        a,b=map(int,sys.argv[6].split('-'))
        if not a<=int(l.split()[0])<=b: continue
    l=re.sub(r'<[^>]*>','',re.sub(r'^\d+\s','',l)).replace('^',''); l=re.sub(r'\bv\. ?mad?\.','vuestra magestad',l)
    for w in re.findall(r'\[\?[^\]]*\]|[^\s\[\]]+(?:\[\?[^\]]*\][^\s\[\]]*)?',l):
        n=norm(w)
        if n: W.append((len(txt),n,'[?' in w)); txt+=n
own=[i for i,(_,n,_) in enumerate(W) for _ in n]
# cipher
tk=[]
for l in open(SG,encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    f=l.split()
    for t in f[1:]:
        u=t.rstrip('?')
        if u in NULL: continue
        if u.startswith('='): tk.append((f[0],u,'C',norm(u[1:])))
        elif u.startswith(('[','{','^')): tk.append((f[0],u,'K','*'))
        elif u in B: tk.append((f[0],u,'S',None))
        else: tk.append((f[0],u,'K',K.get(u) or '*'))
tk=[t for t in tk if t[3]!='']
def s(S): return ''.join(S.get(u,'.') if k=='S' else v for _,u,k,v in tk)
kind=''.join('S' if k=='S' else k*len(v) for _,_,k,v in tk); pos=[]
for i,(_,_,k,v) in enumerate(tk): pos+=[i]*(1 if k=='S' else len(v))
def run(L,m=False):
    o=subprocess.run([AL]+(['map'] if m else []),input='\n'.join([txt,kind]+L)+'\n',capture_output=True,text=True,check=True).stdout.splitlines(); assert len(o)==len(L)
    return [list(map(int,x.split())) for x in o]
VB={k:norm(v) for k,v in B.items()}; n=kind.count('S')
g=random.Random(20261224); ks=list(VB); mix=[];fam=[]
while len(mix)<1000:
    v=[VB[x] for x in ks]; g.shuffle(v); mix.append(dict(zip(ks,v)))
while len(fam)<1000:
    t=dict(VB)
    for f in FAM:
        v=[VB[x] for x in f]; g.shuffle(v); t.update(zip(f,v))
    if t!=VB: fam.append(t)
b=run([s(VB)],True)[0]; hb,mp=b[0],b[1:]; ha=run([s(REPO)])[0][0]
cm=[x[0] for x in run([s(t) for t in mix])]; cf=[x[0] for x in run([s(t) for t in fam])]
print('cipher tokens %d (signs %d, codes %d of which without value %d, clear words %d); clear text %d words, %d letters'%(len(tk),n,sum(t[2]=='K' and t[1] in K for t in tk),sum(t[2]=='K' and t[3]=='*' for t in tk),sum(t[2]=='C' for t in tk),len(W),len(txt)))
P=lambda x:'%d of %d, %.1f %%'%(x,n,100*x/n)
print('1. letters written with signs that stand against the same letter of the clear text')
print('   adopted table:',P(hb)); print('   repository table, first value:',P(ha))
print('   1,000 mixed keys (values dealt out at random): best',P(max(cm)),'mean',P(round(sum(cm)/1000)))
r=sum(x>=hb for x in cf); print('   1,000 tables with values exchanged between look-alike signs: best',P(max(cf)),'; as good as the adopted table: %d'%r)
ok1=hb/n>=.85 and hb/n>=max(cm)/n+.30 and r<=10 and hb>ha; print('   criterion 1:','PASS' if ok1 else 'FAIL')
print('2. each form hidden in turn: the letters of the clear text that stand opposite'); bad=0; U=[k for k in ks if any(t[1]==k and t[2]=='S' for t in tk)]
for k,o in zip(U,run([s({x:v for x,v in VB.items() if x!=k}) for k in U],True)):
    c=collections.Counter(txt[o[1+i]] if o[1+i]>=0 else '-' for i in range(len(kind)) if kind[i]=='S' and tk[pos[i]][1]==k); m=sum(c.values()); q=collections.Counter({x:y for x,y in c.items() if x!='-'}); top=q.most_common(1)[0] if q else ('-',0)
    st='too few' if sum(q.values())<5 else 'supported' if q[VB[k]]==top[1] and top[1]>0 else 'CONTRADICTED'; bad+=st=='CONTRADICTED'
    print('   %-3s %s  %4d places, %4d %s  %s  %s'%(k,B[k],m,q[VB[k]],VB[k],st,' '.join('%s%d'%z for z in c.most_common(5))))
print('   criterion 2: %d contradicted;'%bad,'PASS' if bad<=1 else 'FAIL')
# words
inv=collections.defaultdict(list)
full=s(VB)
for i,j in enumerate(mp):
    if j>=0: inv[j]=i
rows=[]
for wi,(a,w,q) in enumerate(W):
    p=[inv.get(j) for j in range(a,a+len(w))]; hit=[x for x in p if x is not None]
    if hit and all(kind[x]=='C' for x in hit): st='clear'
    elif None in p or any(y!=x+1 for x,y in zip(p,p[1:])) or any(full[x]!=w[i] for i,x in enumerate(p)): st='no'
    else: st='yes'
    tt={pos[x] for x in hit}; rows.append((w,st,w in NAMES or (w=='rei' and False),all(tk[x][2]=='S' for x in tt) if tt else False,any(tk[x][1] in DEC for x in tt),hit))
E=[r for r in rows if r[1]!='clear']; Q=lambda x,y:'%d of %d, %.1f %%'%(x,y,100*x/y)
H=[r for r in E if r[1]=='yes']; NN=[r for r in E if not r[2]]
print('3. words of the clear text spelled in full by the decode, in place (words that R9614 has in clear left out: %d)'%(len(rows)-len(E)))
print('   with names:',Q(len(H),len(E))); print('   without names:',Q(sum(r[1]=='yes' for r in NN),len(NN)))
print('   of these, spelled with signs only: %d; with at least one code group: %d; resting on a code value taken from this same clear text (dec2026): %d'%(sum(r[3] for r in H),sum(not r[3] for r in H),sum(r[4] for r in H)))
print('   leaving out every word that touches such a code: with names',Q(sum(not r[4] for r in H),sum(not r[4] for r in E)))
print('4. the six proposed code values (not used above): clear text opposite, two words either side')
for i,(ref,u,k,v) in enumerate(tk):
    if u in ('paf','xog','mug','pil','no','dog') and k=='K':
        x=[z for z in range(len(pos)) if pos[z]==i]; js=[mp[z] for z in range(max(0,x[0]-6),min(len(mp),x[-1]+7)) if mp[z]>=0]
        ws=range(own[min(js)],own[max(js)]+1) if js else []; print('  ',ref,u,'|',' '.join(W[y][1] for y in ws),'| decode',''.join(full[max(0,x[0]-6):x[0]])+'<'+v+'>'+full[x[-1]+1:x[-1]+7])
print('5. words not spelled in place:'); print('  ',' '.join(r[0] for r in E if r[1]=='no'))
