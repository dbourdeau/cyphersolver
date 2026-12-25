import sys
c=dict(sure=0,probable=0,restored=0,unresolved=0)
for l in open(sys.argv[1],encoding='utf-8'):
    if not l.startswith('L'): continue
    for w in l.split()[1:]:
        if w in ';.': continue
        c['probable' if w[0]=='{' else 'restored' if w[0]=='[' else 'unresolved' if w[0]=='‹' else 'sure']+=1
n=sum(c.values()); print(c,'words',n,'sure share (truncated) 0.%03d'%(c['sure']*1000//n),'sure+probable 0.%03d'%((c['sure']+c['probable'])*1000//n))
