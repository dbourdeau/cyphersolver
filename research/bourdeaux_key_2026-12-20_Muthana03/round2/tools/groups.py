import sys,csv
gs=[]
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'):
    gs+=[g for g in r['groups'].split() if g!='-']
open(sys.argv[2],'w').write(' '.join(gs)); print(len(gs))
