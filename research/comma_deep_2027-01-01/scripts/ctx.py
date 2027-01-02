"""Show lines around candidates. usage: ctx.py data_dir vocab_dir ranked_lines.tsv row[,row..] [before after]   rows are shelfmark-fragment@line"""
import sys,gzip,json,collections,re,glob,os
d,vd,f,q=sys.argv[1:5];b,a=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (3,3);W=collections.defaultdict(list)
want=[x.split('@') for x in q.split('|')]
for l in open(f,encoding='utf8'):
    r=l.rstrip('\n').split('\t')
    for s,t in want:
        if t in r[23] and s in r[1]:W[r[4]].append((int(r[6]),r[5],r[7]))
F=collections.defaultdict(list)
loc={l.split('\t')[2]:l.split('\t')[1] for l in open(vd+'/docs.tsv',encoding='utf8')}
for m in W:F[loc.get(m)].append(m)
for fn,M in F.items():
    for s in gzip.open(os.path.join(d,fn),'rt',encoding='utf8') if fn else ():
        h=re.search(r'"man":"([^"]*)"',s[:600])
        if not h or h[1] not in M:continue
        j=json.loads(s);L=[(p,l) for p in j['pages'] for l in p['l']]
        for i,pg,pl in W[j['man']]:
            print('##',j['id'],j['d0'],pg,pl,j['man'])
            for k in range(max(0,i-b),min(len(L),i+a+1)):
                p,l=L[k];print('  >' if k==i else '   ',l[7][:4],[round(l[2]/p['w'],2),round(l[3]/p['h'],2)],l[6]) if p['p']==pg else None
