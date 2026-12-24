# compte.py CLE DOSSIER_TRANSCRIPTIONS : mots chiffres par piece : clair d'epoque / A / B / C / ouvert ; avec et sans les noms (lettre et nombre). Un mot vaut son nombre le plus faible. Nombres distincts et sans valeur.
import sys,re,collections
K={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>2 and r[1] in('A','B','C')}
Z=collections.Counter();H=collections.Counter();D=set();tok=0
for p in 'PS_undated letter_24jan1778 PS_w714_127 PS_13nov1778 PS_before_11dec1778 18mar1778 letter_before_18mar1778 PS_feb1778 letter_7mar1778 letter_16feb1779'.split():
    t=''
    for l in (x.strip() for x in open(f'{sys.argv[2]}/{p}.txt') if x[0]!='#' and x.strip()):
        k,x=l.split(': ',1);t+=(' §' if p in('letter_24jan1778','PS_w714_127','PS_13nov1778') or p=='PS_undated' and 'b2.2'<=k<='c4.2' else ' ¤')+re.sub(r'<[^>]*>','',x.split('#')[0])
    if p=='letter_24jan1778': t=t.replace('. 992. aux','. aux')
    t=re.sub(r'\?\.313','P313',t);t=re.sub(r'\b([A-Z])(?:\. ?| )(?=\d)',r'\1',t);t=re.sub(r'-\s*([§¤])','-',t)
    c=collections.Counter();h=collections.Counter();z=False;f=collections.Counter();n=0;d=set()
    for m in re.finditer(r"([§¤])|([A-Z]?\d+(?:-(?:[A-Z]?\d+|[a-z]{1,3}\b))*)-?\.?(\{[^}]*\})?",t):
        if m[1]: z=m[1]=='§';continue
        g=re.findall(r'[A-Z]?\d+',m[2]);n+=len(g);d|=set(g);q='clair' if m[3] or z else max((K[x][1] if x in K else 'ouvert') for x in g)
        c[q]+=1
        if g[0].isdigit(): h[q]+=1
    D|=d;tok+=n;Z+=c;H+=h;s=sum(c.values());print(p,'nombres',n,'distincts',len(d),'; mots',s,dict(c),'clair ou A',round((c['clair']+c['A'])/s,3),'; hors noms',sum(h.values()),dict(h))
for n,c in(('TOTAL',Z),('TOTAL hors noms',H)):
    s=sum(c.values());a=c['clair']+c['A'];r=s-c['clair'];print(n,s,dict(c),'clair ou A',a,round(a/s,3),'; sans clair',r,'dont A',c['A'],round(c['A']/r,3),', A ou B',c['A']+c['B'],round((c['A']+c['B'])/r,3))
o=sorted(D-set(K));print('nombres',tok,'distincts',len(D),'sans valeur',len(o),':',' '.join(o))
