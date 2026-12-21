import sys,subprocess,re
sys.path.insert(0,'.')
from pipeline import docs,run,M
D=docs(); m=c=w=0
for X in D:
    od='ho2_'+X[0].strip('_'); others=[d for d in D if d!=X]
    run(['consolidate_v50.py',','.join('%s/%s'%(od,d[0]) for d in others),'../data/%s/kv.tsv'%od])
    run(['mkkey.py','../data/%s/kv.tsv'%od,'../data/%s/dkv.tsv'%od,'aligned-multi,aligned+1808'])
    o=run([M,'../data/%s/dkv.tsv'%od,'../data/%s.txt'%X[1],'../data/%s.txt'%X[2],'1808','100'])
    d=dict(re.findall(r'(\w+)=([\d.]+)',o)); s=float(d['score']); n=int(d['mots_decodes'])
    m+=s*n; c+=n; w+=int(d['mots_clair']); print(X[3],o,flush=True)
print('variant pooled prec %.3f decoded %d/%d (%.0f%%) correct %.0f (%.0f%%)'%(m/c,c,w,100*c/w,m,100*m/w))
