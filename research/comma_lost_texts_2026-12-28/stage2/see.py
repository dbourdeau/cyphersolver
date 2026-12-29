from rd import *
runs=json.load(open('runs.json',encoding='utf8'));N=int(sys.argv[1]);C=int(sys.argv[2])
yr=lambda r:int(str(r['nb'])[:4]) if str(r['nb'])[:4].isdigit() else 9999
v=sorted([r for r in runs if yr(r)<1200],key=lambda r:-r['style'])
for r in v[N:N+C]:
    q,o=raw(r['i'],r['start']*4000+1500,r['start']*4000+2050);s,o2=raw(r['i'],(r['start']+r['len']//2)*4000+2000,(r['start']+r['len']//2)*4000+2400)
    d=rec(r['i']);print(f"### {r['ms'][-34:]} {r['nb']} len{r['len']} @{r['start']}/{r['of']} known{r['known']:.2f} st{r['style']:.3f}\nA {' / '.join(o)[:640]}\nB {' / '.join(o2)[:430]}")
