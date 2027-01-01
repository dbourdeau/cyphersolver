"""Packs the catalogue fields of every CoMMA record (meta/*.json, from hop.py) into docs/comma/books.js and names.js."""
import json,glob,re,math,base64,sys,collections as C,random
import numpy as np
sys.stdout.reconfigure(encoding='utf8')
OUT=sys.argv[1]
# where each town lies: longitude, latitude
G={'Paris':(2.35,48.857),'Troyes':(4.075,48.297),'Reims':(4.034,49.254),'Arras':(2.777,50.291),'Saint-Omer':(2.261,50.75),'Charleville-Mézières':(4.72,49.774),'Tours':(.688,47.394),'Toulouse':(1.444,43.605),'Amiens':(2.296,49.894),'Munich':(11.576,48.137),'Bordeaux':(-.58,44.838),'Angers':(-.551,47.474),'Metz':(6.176,49.12),'Valenciennes':(3.523,50.357),'Lille':(3.057,50.629),'Autun':(4.299,46.951),'Le Mans':(.199,48.008),'Bourges':(2.399,47.081),'Soissons':(3.323,49.382),'Boulogne-sur-Mer':(1.614,50.726),'Avranches':(-1.36,48.685),'Auxerre':(3.573,47.798),'Besançon':(6.024,47.238),'Chantilly':(2.471,49.194),'Chartres':(1.489,48.446),'Saint-Gall':(9.377,47.424),'Oxford':(-1.258,51.752),'Douai':(3.08,50.371),'Alençon':(.091,48.432),'Grenoble':(5.724,45.188),'Beaune':(4.839,47.026),'Berlin':(13.405,52.52),'Cambrai':(3.235,50.176),'Chaumont':(5.139,48.111),'Albi':(2.148,43.929),'Caen':(-.371,49.183),'Vendôme':(1.066,47.793),'Vesoul':(6.155,47.62),'Sées':(.172,48.605),'Bayeux':(-.703,49.276),'Sens':(3.283,48.197),'Chambéry':(5.921,45.564),'Nantes':(-1.553,47.218),'Dijon':(5.041,47.322),'Nîmes':(4.361,43.837),'Rennes':(-1.678,48.117),'Colmar':(7.358,48.079),'Lyon':(4.835,45.764),'Semur-en-Auxois':(4.333,47.49),'Valognes':(-1.47,49.508),'Chalon-sur-Saône':(4.853,46.78),'Mâcon':(4.828,46.306),'Rodez':(2.574,44.351),'Rouen':(1.1,49.443),'Tournai':(3.389,50.606),'Le Puy-en-Velay':(3.885,45.043),'Provins':(3.299,48.56),'Laon':(3.624,49.564),'Montpellier':(3.877,43.611),'Melun':(2.66,48.54),'Auch':(.586,43.646),'Langres':(5.333,47.863),'Meaux':(2.878,48.96),'Orléans':(1.909,47.903),'Conches-en-Ouche':(.944,48.96),'Saint-Quentin':(3.287,49.848),'Strasbourg':(7.752,48.573),'Bergues':(2.432,50.968),'Fécamp':(.374,49.758),'Marseille':(5.37,43.297),'Neufchâtel-en-Bray':(1.441,49.733),'Épernay':(3.96,49.04),'Évreux':(1.151,49.024),'Annecy':(6.129,45.899),'Avignon':(4.806,43.949),'Cherbourg-en-Cotentin':(-1.616,49.633),'Châteaudun':(1.338,48.07),'Clermont-Ferrand':(3.082,45.777),'Dole':(5.49,47.092),'Foix':(1.605,42.965),'Narbonne':(3.004,43.184),'Plancherine':(6.31,45.68),'Saint-Claude':(5.864,46.387),'Bourg-en-Bresse':(5.226,46.205),'Cahors':(1.44,44.448),'Châteauroux':(1.691,46.81),'Mulhouse':(7.339,47.75),'Nevers':(3.159,46.99),'Roanne':(4.068,46.036),'Valence':(4.892,44.933),'Versailles':(2.13,48.804),'Zurich':(8.541,47.377),'Châlons-en-Champagne':(4.367,48.957),'Verdun':(5.383,49.16),'Abbeville':(1.834,50.105),'Arles':(4.628,43.677),'Avallon':(3.908,47.49),'Bagnères-de-Bigorre':(.149,43.065),'Bar-sur-Aube':(4.706,48.233),'Carpentras':(5.048,44.055),'Castres':(2.241,43.606),'Cluny':(4.659,46.434),'Gannat':(3.198,46.1),'Haguenau':(7.79,48.816),'Le Havre':(.108,49.494),'Limoges':(1.261,45.834),'Lisieux':(.226,49.146),'Noyon':(3.0,49.581),'Poitiers':(.34,46.58),'Portet-sur-Garonne':(1.405,43.523),'Prague':(14.438,50.076),'Quimper':(-4.1,47.996),'Rome':(12.454,41.904),'Saumur':(-.077,47.26),'Tarbes':(.078,43.233),'Toulon':(5.928,43.125),'Ambierle':(3.893,46.105),'Blois':(1.335,47.586),'Coutances':(-1.444,49.047),'Dainville':(2.726,50.281),'Dunkerque':(2.377,51.034),'Montbrison':(4.065,45.608),'Moûtiers':(6.534,45.484),'Saint-Brieuc':(-2.765,48.514),'Tournus':(4.912,46.563),'Annonay':(4.671,45.24),'Dreux':(1.366,48.737),'Ganagobie':(5.908,44.0),'Saint-Pétersbourg':(30.31,59.94)}
G.update({'Aix-en-Provence':(5.45,43.53),'Solesmes':(-.3,47.85),'Sélestat':(7.45,48.26),'Nice':(7.27,43.7),'Vienne':(4.87,45.53),'Nancy':(6.18,48.69),'Montauban':(1.35,44.02),'Leuven':(4.7,50.88),'Moulins':(3.33,46.57),'Saint-Dié-des-Vosges':(6.95,48.28),'Tonnerre':(3.97,47.86),'Pontarlier':(6.35,46.9),'Loches':(1.0,47.13),'Figeac':(2.03,44.61),'Salins-les-Bains':(5.88,46.94),'Épinal':(6.45,48.17),'Gap':(6.08,44.56),'Genève':(6.14,46.2),'Gray':(5.59,47.45),'Laval':(-.77,48.07),'Beauvais':(2.08,49.43),'Saint-Mihiel':(5.54,48.89),'Grasse':(6.92,43.66),'Périgueux':(.72,45.18),'Cologny':(6.18,46.22),'Ajaccio':(8.74,41.92),'Honfleur':(.23,49.42),'Draguignan':(6.46,43.54),'Lamballe':(-2.51,48.47),'Montmorot':(5.52,46.67),'Dinan':(-2.05,48.45),'Vire':(-.89,48.84),'Joigny':(3.4,47.98),'Bernay':(.6,49.09),'Perpignan':(2.9,42.7),'Carcassonne':(2.35,43.21),'Vitry-le-François':(4.58,48.72),'Pau':(-.37,43.3),'Agen':(.62,44.2),'La Rochelle':(-1.15,46.16),'Bruxelles':(4.35,50.85),'Vatican':(12.45,41.9),'Cité du Vatican':(12.45,41.9),'Lausanne':(6.63,46.52),'Fribourg':(7.16,46.8),'Bern':(7.44,46.95),'Basel':(7.59,47.56),'Einsiedeln':(8.75,47.13),'Aurillac':(2.44,44.93),'Saint-Étienne':(4.39,45.44),'Compiègne':(2.83,49.42),'Senlis':(2.59,49.2),'Pontoise':(2.1,49.05),'Mende':(3.5,44.52),'Alès':(4.08,44.12),'Lunel':(4.13,43.68),'Brive-la-Gaillarde':(1.53,45.16),'Tulle':(1.77,45.27),'Angoulême':(.16,45.65),'Saintes':(-.63,45.75),'Niort':(-.46,46.32),'Bourbourg':(2.2,50.95),'Hesdin':(2.04,50.37),'Dieppe':(1.08,49.92),'Eu':(1.42,50.05),'Louviers':(1.17,49.21),'Les Andelys':(1.41,49.25),'Saint-Germain-en-Laye':(2.09,48.9),'Fontainebleau':(2.7,48.4),'Château-Thierry':(3.4,49.04),'Nogent-sur-Seine':(3.5,48.49),'Wissembourg':(7.94,49.04),'Toul':(5.89,48.68),'Belfort':(6.86,47.64),'Montbéliard':(6.8,47.51),'Lons-le-Saunier':(5.55,46.67),'Le Mans ':(0.2,48)})
FIX={'Bern':'Bern'}
OX=re.compile(r'^(Bodleian|Oxford)|College MS|Christ Church|^[A-Z][^.,]* College')
def town(s):
    s=re.sub(r'^France, ','',s)
    if OX.search(s):return 'Oxford'
    t=re.split(r'\. |, ',s)[0].strip();return t if t in G else '?'
R=[m for f in sorted(glob.glob('meta/*.json')) for m in json.load(open(f))]
import os
if os.path.exists('meta_extra.json'):R+=json.load(open('meta_extra.json'))
print('records',len(R),'segments',len(glob.glob('meta/*.json')))
num=lambda v:int(v) if str(v or '').strip().lstrip('-').isdigit() else 0
LA={'Truly Latin':0,'Massively Latin':0,'Truly French':1,'Massively French':1,'Truly bilingual':2,'Massively bilingual':2}
for m in R:m['t']=town(m['shelfmark'] or '')
un=C.Counter(re.split(r'\. |, ',m['shelfmark'] or '-')[0] for m in R if m['t']=='?');print('no town',sum(un.values()),un.most_common(40))
random.seed(5);random.shuffle(R)
cn=C.Counter(m['t'] for m in R);T=[t for t,_ in cn.most_common()];assert len(T)<256;ti={t:i for i,t in enumerate(T)}
y1=[num(m['notBefore']) for m in R];y2=[num(m['notAfter']) for m in R]
print('undated',sum(not a for a in y1),'range',min(a for a in y1 if a),max(y1+y2),'odd',[(a,b) for a,b in zip(y1,y2) if b and b<a][:5])
y1=[a if 700<a<1700 else 0 for a in y1];y2=[b if a and a<=b<1700 else 0 for a,b in zip(y1,y2)]
la=[LA.get(m['language_categorized'],3) for m in R];w=[num(m['tokens']) for m in R]
# circles near their place on the map, pushed apart
K=1.0;rad=np.array([math.sqrt(cn[t])*K+1.2 for t in T]);far={'Saint-Pétersbourg':(17,53.2),'Prague':(12.6,50.6),'Berlin':(11.6,52.4),'Rome':(10.6,42.6),'?':(-4.5,44.2),'Munich':(11,48.4)}
ll=[far.get(t) or G[t] for t in T];P=np.array([((a-2.35)*17.5,-(b-47)*27) for a,b in ll],float);P0=P.copy()
for it in range(2600):
    d=P[:,None]-P[None];q=np.hypot(d[...,0],d[...,1])+1e-6;ov=(rad[:,None]+rad[None]+1.5)-q;np.fill_diagonal(ov,0);ov=np.clip(ov,0,None)
    m=rad**2;sh=m[None]/(m[:,None]+m[None]);P+=((d/q[...,None])*(ov*sh)[...,None]*.5).sum(1)
    if it<2000:P+=(P0-P)*.012
print('overlap left',ov.max().round(2))
x0,y0=(P-rad[:,None]).min(0);x1,y1_=(P+rad[:,None]).max(0)
b64=lambda a,t:base64.b64encode(np.array(a,dtype=t).tobytes()).decode()
sm=[re.sub(r'^France, ','',m['shelfmark'] or '').replace('Bibliothèque nationale de France, Département des manuscrits, ','BnF ').replace('\n',' ') for m in R]
FK={'l8318':r'BnF Latin 8318$','l7497':r'BnF Latin 7497$','l13360':r'BnF Latin 13360$','v59':r'^Valenciennes.*\b59\b','l17868':r'BnF Latin 17868$','b189':r'^Boulogne.*\b189\b','a229':r'^Avranches.*\b229\b','l14167':r'BnF Latin 14167$','l7299A':r'BnF Latin 7299A','l12711':r'BnF Latin 12711$','p1689':r'Berlin.*1689','l13090':r'BnF Latin 13090$','l5294':r'BnF Latin 5294$','sj17':r"John.*\b17\b",'l3719':r'BnF Latin 3719$','l6943':r'BnF Latin 6943$','f571':r'BnF Fran[cç]ais 571$','c14499':r'Clm 14499\b','l17848':r'BnF Latin 17848$','l7161':r'BnF Latin 7161$','l1306':r'BnF Latin 1306$'}
FI={}
for k,p in FK.items():
    h=[i for i,s in enumerate(sm) if re.search(p,s)];print(k,[(sm[i],y1[i],y2[i]) for i in h][:3])
    if h:FI[k]=h[0]
def mani(u):
    m=re.search(r'gallica\.bnf\.fr/iiif/ark:/12148/([^/]+)',u) or None
    if m:return 'g'+m[1]
    m=re.search(r'(bsb\d+)',u);return 'b'+m[1] if m else 'x'
q=lambda u:(re.search(r'Q(\d+)',u or '') or [0,''])[1]
D=dict(n=len(R),towns=T,circles=[[round(float(a),1),round(float(b),1),round(float(r),1)] for (a,b),r in zip(P,rad)],cbox=[round(float(v),1) for v in(x0,y0,x1-x0,y1_-y0)],finds=FI,y1=b64(y1,'<u2'),y2=b64(y2,'<u2'),lang=b64(la,'u1'),town=b64([ti[m['t']] for m in R],'u1'),words=b64(w,'<u4'))
open(OUT+'/books.js','w',encoding='utf8').write('window.BOOKS='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';')
open(OUT+'/names.js','w',encoding='utf8').write('window.NAMES='+json.dumps(dict(s='\n'.join(sm),m='\n'.join(mani(m['iiif_manifest']) for m in R),q='\n'.join(q(m['biblissima_id']) for m in R)),ensure_ascii=False,separators=(',',':'))+';')
print('words',sum(w),'towns',len(T),'lang',C.Counter(la),'dup manifests',len(R)-len({m['iiif_manifest'] for m in R}),'dup ids',len(R)-len({m['biblissima_id'] for m in R}))
