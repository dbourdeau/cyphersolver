import sys,os,pickle,math,re
S=sys.argv[1]; os.environ['LAM']='0.3'
sys.argv=[sys.argv[0],S+'/trans3.txt','it-cinquecento',S]
exec(open(S+'/hc.py',encoding='utf8').read().split("if __name__")[0])
lex=pickle.load(open(S+'/lex.pkl','rb')); TOT=sum(lex.values())
wl={w:math.log(c/TOT) for w,c in lex.items() if c>=3 and len(w)<=16}
signs_,bm,_=pickle.load(open(S+'/best6.pkl','rb'))
mp={s:letters[bm[i]] for i,s in enumerate(signs)}
def segw(s):
    n=len(s); best=[0.0]+[-1e9]*n; bp=[0]*(n+1)
    for i in range(1,n+1):
        for j in range(max(0,i-16),i):
            w=s[j:i]; v=wl.get(w, -9-2.5*len(w)); t=best[j]+v
            if t>best[i]: best[i]=t; bp[i]=j
    out=[];i=n
    while i>0: out.append(s[bp[i]:i]); i=bp[i]
    return out[::-1]
tot=known=0; lines=[]
for ln in open(S+'/trans3.txt',encoding='utf8'):
    ln=ln.rstrip(); n=re.match(r'(\d+)\.',ln).group(1); body=re.sub(r'^\d+\.\s*','',re.sub(r'\{[^}]*\}','',ln))
    parts=[]
    for tok in re.split(r'(\[[^\]]*\])',body):
        if tok.startswith('['): parts.append(tok); continue
        s=''.join(mp.get(c,'') for c in tok if c not in "?'…" and not c.isspace())
        if not s: continue
        ws=segw(s)
        for w in ws:
            tot+=len(w)
            if w in wl and len(w)>=3 and lex[w]>=20: known+=len(w)
        parts.append(' '.join(w if (w in wl and (len(w)>=3 or w in('a','e','i','o','et','di','la','il','lo','si','ne','se','da','in','ma','mi')) ) else '*'+w+'*' for w in ws))
    lines.append(n+'. '+' '.join(parts))
print('\n'.join(lines)); print('covered by known words >=3 letters:',known,'/',tot,round(100*known/tot))
open(S+'/final_decrypt3.txt','w',encoding='utf8').write('\n'.join(lines))
open(S+'/key3.tsv','w',encoding='utf8').write('sign\tletter\tcount\n'+'\n'.join(f'{s}\t{mp[s]}\t{(cx==i).sum()}' for i,s in enumerate(signs)))
