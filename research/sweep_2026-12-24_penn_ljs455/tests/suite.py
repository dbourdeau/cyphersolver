import sys,re,json,random,ast
D=__file__.rsplit('/',1)[0]; sys.path.insert(0,D)
import essai,lm
log={}
for l in open(D+'/sortie-n123.txt'):
    m=re.match(r'([AB]) (M\d) (\{.*)',l)
    if m: log[m[1]+m[2]]=ast.literal_eval(m[3])
res={}
for cop in 'AB':
    for M in ('M0','M1','M2'):
        U=essai.unites(essai.flux(cop,'n123'),M); c,o=essai.code(U); s,k=essai.solve([c],40,400000)[0]
        cle={g:lm.AL[x] for g,x in zip(o,k)}; z=log[cop+M]; assert abs(z['score']-s)<1e-9 and ''.join(cle[x] for x in U)==z['texte'],cop+M
        res[cop+M]=dict(z,cle=cle)
print('cles identiques au journal')
F=json.load(open(D+'/fixes.json')); rng=random.Random(456)
for cop in 'AB':
    for nom,K in F.items():
        if nom=='note': continue
        K={a:b for a,b in K.items() if b in lm.I}
        for M in ('M0','M1'):
            z=essai.permut(essai.unites(essai.flux(cop,'n123'),M),K,rng); res[f'fixe {cop} {nom} {M}']=z; print('FIXE',cop,nom,M,{a:round(b,4) for a,b in z.items()})
a,b=res['AM0']['cle'],res['BM0']['cle']; S=essai.flux('A','n123'); print('M0 : signes de n123 recevant la meme lettre avec les cles A et B',sum(a[x]==b.get(x) for x in S),'/',len(S))
json.dump(res,open(D+'/resultat-n123.json','x'),ensure_ascii=False,indent=1)
