import re,sys,pathlib
src=pathlib.Path(sys.argv[1]).read_text()
txt=src.split('## Reading',1)[1].strip().replace('Postscript: ','')
COMMON=[('[t farbar]','‹t› ‹farbar›'),('[roturi]','‹roturi›'),('discorc[i]','[discorci]'),
 ('negociava [...] a uno','negociava ‹…› ‹…› ‹…› ‹…› ‹…› a uno'),('[luo]','‹luo›'),('[contentrare]','‹contentrare›'),
 ('[avarne]','‹avarne›'),('ultima [...] a scritto','ultima ‹…› ‹…› a scritto'),('[ea]','‹ea›'),('[a] sua','‹a› sua'),
 ('ataca[...]','ataca ‹…›'),('de[...] in','de ‹…› ‹…› in'),('[qal]','‹qal›'),('[ri]','‹ri›'),('so[?]','‹so…›'),
 ('[sifione]','‹sifione›'),('[mali ere]','‹mali› ‹ere›'),('[qaella]','‹qaella›'),('dongari','‹dongari›'),
 ('reassi[o]e','[reassioe]'),("l'anno [...] e ne","l'anno ‹…e› ne"),('del [...] novembre','del ‹…› ‹…› novembre'),('[fte]','‹fte›'),
 ('[?Iulio], como','{Iulio}, como'),('misere [?Iulio] non','misere {Iulio} non')]
BEFORE=COMMON+[('[?Discorendo]','{Discorendo}'),('[?Maximiliano]','{Maximiliano}'),('[?ragione]','{ragione}'),('[?credo]','{credo}'),('[?risposto]','{risposto}')]
AFTER=[c for c in COMMON if not c[0].startswith('[?Iulio], como')]+[('[?Iulio], como','Iulio, como'),('[?Discorendo]','Discorendo'),('[?Maximiliano]','Masimiliano'),('[?ragione]','‹regione›'),('[?credo]','credo'),('[?risposto]','risposto')]
def ann(rules):
    t=txt
    for a,b in rules:
        assert t.count(a)>=1,(a,t.count(a)); t=t.replace(a,b,1)
    assert '[' not in t.replace('[discorci]','').replace('[reassioe]',''), re.findall(r'\[[^\]]*\]',t)
    return t
def count(t):
    toks=[w for w in re.split(r"[\s']+",t) if re.sub(r'[^\w‹›{}\[\]…]','',w)]
    c={'sure':0,'prob':0,'rest':0,'unres':0}
    for w in toks:
        if '‹' in w: c['unres']+=1
        elif '{' in w: c['prob']+=1
        elif '[' in w: c['rest']+=1
        else: c['sure']+=1
    n=len(toks); r=c['sure']+c['prob']+c['rest']
    return n,c,r
for name,rules in (('before',BEFORE),('after',AFTER)):
    t=ann(rules); n,c,r=count(t)
    chars=len(re.sub(r'\W','',t))
    print(name,n,c,'read by sense',r,round(r/n,4),'sure only',round(c['sure']/n,4),'letters',chars)
    open(name+'.txt','w').write(t)
