# usage: python -X utf8 -I least_greek_list.py iphi.json   lists the inscriptions of 15 to 250 letters that look least like Greek, for reading by eye
import json,re,sys,math
from collections import Counter
sys.stdout.reconfigure(encoding='utf8')
J=json.load(open(sys.argv[1],encoding='utf8'))
def cl(t): return re.sub(r'[\[\]]','',t.replace('ς','σ'))
wc=Counter(); T3=Counter(); T2=Counter()
rows=[]
for j in J:
    t=cl(j['text']); ws=set(re.findall('[α-ωϛϟϙϡ]+',t)); wc.update(ws)
    r=re.sub(r'[^α-ω\-0]','',t).replace('0','-')
    for p in set(r.split('-')):
        if len(p)>30:
            for a in range(len(p)-2): T3[p[a:a+3]]+=1; T2[p[a:a+2]]+=1
    rows.append((j,t))
N=24
def lm(p): return sum(math.log((T3[p[a:a+3]]+.3)/(T2[p[a:a+2]]+.3*N)) for a in range(len(p)-2))/(len(p)-2)
out=[]
bad=re.compile('Eteocr|Carian|Karisch|Phryg|Lemn|Thrac|Messap|Osc|Celt|Gaul|alphabet|abeced|Sidet|Pisid',re.I)
for j,t in rows:
    ws=re.findall('[α-ωϛϟϙϡ]+',t); L=sum(map(len,ws))
    if not 15<=L<=250: continue
    dens=L/len(re.sub(r'\s','',t))
    if dens<.8: continue
    kn=sum(len(w) for w in ws if len(w)>=4 and wc[w]>=4)/L
    if kn>.12: continue
    p=re.sub('[^α-ω]','',t)
    if len(p)<15 or len(set(p))<8: continue
    m=lm(p)
    out.append((m,j['id'],(j.get('metadata') or '')[:90],t[:170]))
out.sort(); print(len(out))
for o in out[:130]: print('%.2f %s|%s|%s'%o)
