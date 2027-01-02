"""Print text around lines. usage: show.py data_dir before after "City|shelf-end@page@text" ...   (text: a fragment of the line, or blank for the whole page)"""
import sys,gzip,json,re,glob
from multiprocessing import Pool
d,b,a,*Q=sys.argv[1:];b,a=int(b),int(a);Q=[q.split('@') for q in Q]
def one(f):
    O=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        i=re.search(r'"id":"([^"]*)"',s[:400]);i=i[1] if i else ''
        W=[q for q in Q if i.startswith(q[0].split('|')[0]) and re.search(r'(^|[\s,])'+re.escape(q[0].split('|')[1])+'$',i)]
        if not W:continue
        j=json.loads(s);L=[(p,l) for p in j['pages'] for l in p['l']]
        for q in W:
            O.append('\n## %s %s %s %s | %s %s'%(j['id'],j['d0'],j['lang'],j['man'],q[1],q[2]));hit=0
            for k,(p,l) in enumerate(L):
                if p['p'].split('-')[0]!=q[1]:continue
                F=lambda P,x,c:O.append(f"{c} {x[7][:4]} {x[2]/max(P['w'],1):.2f} {x[3]/max(P['h'],1):.2f} {x[0]} {x[6]}")
                if not q[2]:F(p,l,' ');continue
                if q[2] in l[6]:
                    hit+=1
                    for m in range(max(0,k-b),min(len(L),k+a+1)):
                        if L[m][0] is p:F(*L[m],'  >' if m==k else '   ')
                    if hit>2:break
    return O
if __name__=='__main__':
    with Pool(2) as p:
        for O in p.imap_unordered(one,glob.glob(d+'/*.jsonl.gz')):
            if O:print('\n'.join(O))
