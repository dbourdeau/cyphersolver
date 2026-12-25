# compte_pieces.py CLE DOSSIER_TRANSCRIPTIONS : par piece, mots chiffres : clair d'epoque / A / B / C / ouvert ; avec et sans noms. Le P.S. non date : tout mot de b2.2 a c4.2 a son clair (vue 74), et les mots {}.
import sys,re,collections
K={r[0]:r[1] for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[1])) if len(r)>2 and r[1] in 'ABC'}
T=collections.Counter();H=collections.Counter()
for p in 'PS_undated PS_before_11dec1778 18mar1778 letter_before_18mar1778 PS_feb1778 letter_7mar1778'.split():
    L=[l.strip() for l in open(f'{sys.argv[2]}/{p}.txt') if l[0]!='#'];t=''
    for l in L:
        k,x=l.split(': ',1); t+=(' §' if p=='PS_undated' and 'b2.2'<=k<='c4.2' else ' ¤')+x
    t=re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',t);t=re.sub(r'-\s*([§¤])',r'-',t)
    c=collections.Counter();h=collections.Counter();z=False
    for m in re.finditer(r"([§¤])|([A-Z]?\d+(?:-(?:[A-Z]?\d+|[a-z]{1,3}\b))*)-?\.?(\{[^}]*\})?",t):
        if m[1]: z=m[1]=='§';continue
        g=re.findall(r'[A-Z]?\d+',m[2]);w='clair' if m[3] or z else max(K.get(x,'ouvert') for x in g)
        c[w]+=1
        if g[0].isdigit(): h[w]+=1
    T+=c;H+=h;s=sum(c.values());print(p,s,dict(c),'clair ou A',c['clair']+c['A'],round((c['clair']+c['A'])/s,3),'; hors noms',sum(h.values()),h['clair']+h['A'])
for n,c in(('TOTAL',T),('TOTAL hors noms',H)):
    s=sum(c.values());print(n,s,dict(c),'clair ou A',c['clair']+c['A'],round((c['clair']+c['A'])/s,3),'; sans clair',s-c['clair'],'dont A',c['A'],round(c['A']/(s-c['clair']),3))
