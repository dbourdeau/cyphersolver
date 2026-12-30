import sys,re,random,json; B=sys.argv[1]; sys.path.insert(0,B+'/scripts')
from score2 import *
key={}
for l in open(B+'/cle_gelee.tsv',encoding='utf8').read().split('\n')[1:]:
    p=l.split('\t')
    if len(p)>1: key[p[0]]=p[1]
def runs(pages):
    txt=' '.join(l.split('|',1)[1] for l in open(B+'/copie-A/copie.txt',encoding='utf8') if re.match(r'\d+\.\d+ \|',l) and l[:3] in pages)
    out=[]
    for seg in re.split(r'<<.*?>>',txt):
        t=re.findall(r'\d+[a-z]?|[^\W\d_]+',seg.replace('[blank]',' '))
        if t: out.append(t)
    return out
D={'21 fev 1829':runs(('201','202')),'27 mai 1829':runs(('410','411'))}
allr=[r for v in D.values() for r in v]
dec=lambda rs,k:[''.join(k.get(x,'#') for x in r) for r in rs]
lex=lexicon(B+'/source-info/djvu.txt')
res={'signes':sum(map(len,allr)),'sans_valeur':sum(x not in key for r in allr for x in r),'score_total':score(dec(allr,key),lex)}
for n,v in D.items(): res[n]={'signes':sum(map(len,v)),'suites':len(v),'sans_valeur':sum(x not in key for r in v for x in r),'score':score(dec(v,key),lex)}
R=random.Random(30122026); ks=list(key); w=[]
for _ in range(200):
    vs=[key[k] for k in ks]; R.shuffle(vs); w.append(score(dec(allr,dict(zip(ks,vs))),lex))
res['temoins']={'n':200,'max':max(w),'moyenne':sum(w)/200}
res['reussite']=res['score_total']>=.85 and res['score_total']>=max(w)+.30
json.dump(res,open(B+'/MESURE.json','x'),indent=1,ensure_ascii=False); print(json.dumps(res,indent=1,ensure_ascii=False))
with open(B+'/DECODAGE_BRUT.txt','x') as f:
    for n,v in D.items():
        f.write('== '+n+'\n'); f.write('\n'.join(dec(v,key))+'\n')
