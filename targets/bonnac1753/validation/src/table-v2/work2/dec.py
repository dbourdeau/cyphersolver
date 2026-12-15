import re,sys,csv
T={}
for r in csv.DictReader(open('TABLE-BONNAC.tsv'),delimiter='\t'):
    T[r['code']]=(r['valeur'],r['statut'])
def groups(f):
    g=[]
    for l in open(f):
        if l.startswith('#') or l.startswith('=='): continue
        l=l.split('#')[0] if False else l
        for x in l.split():
            g.append(x.strip('^'))
    return g
if __name__=='__main__':
    for f in sys.argv[1:]:
        g=groups(f); print('==',f,len(g))
        out=[]
        for i,x in enumerate(g):
            v,s=T.get(x,('',''))
            if s=='sûr': o=v
            elif s=='probable': o=v+'?'
            elif s=='nul': o='ø'+x
            else: o='['+x+']'
            out.append(o)
        for i in range(0,len(out),12):
            print(i,' · '.join(out[i:i+12]))
            print('    ',' '.join(g[i:i+12]))
