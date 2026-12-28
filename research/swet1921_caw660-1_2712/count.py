import re,sys
for f in sys.argv[1:]:
    t=open(f).read().split()
    toks=[w for w in t if re.search(r'[а-я]',w)]
    bad=[w for w in toks if '~' in w]; reps=sum(len(w.split('~')[0].split('-')) if False else max(1,len(w.split('~')[1].split('-'))) for w in bad)
    sure=len(toks)-len(bad); tot=sure+reps
    # check literal: concatenation of decrypted side equals decryption
    lit=re.sub(r'[^а-я]','',''.join(w.split('~')[0] for w in t))
    dec=re.sub(r'[^а-я]','',open(f.replace('division','decryption')).read())
    print(f.split('/')[-1],'sure',sure,'of',tot,'=%.1f%%'%(100*sure/tot),'| literal side == decryption:',lit==dec or [i for i,(a,b) in enumerate(zip(lit,dec)) if a!=b][:3])
