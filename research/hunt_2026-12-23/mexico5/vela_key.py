"""Key sent by Luis Vela to Carranza, 15 May 1915 (CEHM-Carso XXI.39.4294.1, image 4): table 4 x 8, two-figure groups.
Tried on every Mexican text of 1910-1922 in catalogue.json and in the hunt records that has two-figure groups: row-column and column-row."""
import json,re,glob,sys,os
sys.stdout.reconfigure(encoding='utf-8'); R=os.path.dirname(os.path.abspath(__file__))+'/../../../'
rows='4132'; cols='25163748'; T=['A E I M P T Y W','B F J N Q U Z','C G K Ñ R V rr','D H L O S X ll']
RC={}; CR={}
for r,l in zip(rows,T):
    for c,x in zip(cols,l.split()): RC[r+c]=x.lower(); CR[c+r]=x.lower()
def it(o,p=''):
    if isinstance(o,str): yield p,o
    elif isinstance(o,dict):
        for k,v in o.items(): yield from it(v,p+'/'+k)
    elif isinstance(o,list):
        for v in o: yield from it(v,p)
E=[(e['id'],e['title'],e) for e in json.load(open(R+'catalogue.json',encoding='utf8'))['entries']]
for f in glob.glob(R+'research/hunt_2026-12-2*/mexico*/*.json')+glob.glob(R+'research/hunt_2026-12-2*/cehm*/*.json'):
    j=json.load(open(f,encoding='utf8'))
    if isinstance(j,list): E+=[(f[-28:],x.get('title') or '',x) for x in j if isinstance(x,dict)]
n=0
for i,t,e in E:
    s=json.dumps(e,ensure_ascii=False)
    if not re.search('Mex|Méx|CEHM|SEDENA|Carranza|Villa|Huerta',s): continue
    for p,x in it(e):
        g=re.findall(r'\d+',x); 
        for m in re.finditer(r'(?:\b\d{2}\b[ .,\-–·]*){6,}',x):
            g=re.findall(r'\d\d',m[0])
            for nm,K in(('rc',RC),('cr',CR)):
                c=sum(y in K for y in g)/len(g)
                if c>.9: n+=1; print(i,t[:60],nm,''.join(K.get(y,'·') for y in g))
print(n,'candidate runs')
