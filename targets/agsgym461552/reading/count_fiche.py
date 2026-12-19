import re,sys
L=[l.rstrip('\n').split('|',1) for l in open('lect.txt',encoding='utf-8') if l.strip()]
txt=' '.join(b for a,b in L)
txt=re.sub(r'-\s+-','',txt)
open('suivi.txt','w').write(txt)
toks=re.findall(r'\{[^}]*\}|\[[^\]]*\]|‹[^›]*›|\S+',txt)
s=p=r=i=0;ic=0;chars=0
for t in toks:
    if t.startswith('{'): p+=1; chars+=len(t)-2
    elif t.startswith('['): r+=1; chars+=len(t)-2
    elif t.startswith('‹'):
        n=len(re.sub(r'\?[A-Za-zɘᵖë+]*','x',t[1:-1])); n=max(1,round(n/5)); i+=n; ic+=1; chars+=len(t)-2
    else: s+=1; chars+=len(t)
tot=s+p+r+i
print('sûrs',s,'prob',p,'rest',r,'irr(mots)',i,'irr(blocs)',ic,'total',tot,'pct_surs',round(100*s/tot,1),'pct_lu',round(100*(s+p)/tot,1),'car',chars)
print(txt)
