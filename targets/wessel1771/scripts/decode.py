import sys,re
key={l.split('\t')[0]:l.strip().split('\t')[1] for l in open('key.tsv',encoding='utf8').readlines()[1:]}
for fn in sys.argv[1:]:
    for l in open(fn,encoding='utf8'):
        if l.startswith('#') or ' : ' not in l: continue
        i,r=l.rstrip().split(' : ',1)
        r=re.sub(r'\[.*?\]','',r)
        out=[]
        for w in r.split('/'):
            out.append(''.join(key.get(t,'_' if t not in(',','.',';') else '') for t in w.split()))
        print(i,' '.join(out))
