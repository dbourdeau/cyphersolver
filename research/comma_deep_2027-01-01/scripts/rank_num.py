"""Number-cipher candidates without calendars, dates and counting. usage: rank_num.py num.tsv data_file
A step is ordinary when it is 0, 1, 2 up or 1 down, or 8 or 11 up in the 19-year cycle (golden numbers). Kept: 7+ numbers, 5+ different, at most 40% ordinary steps. Then a planted test: Latin text written in numbers."""
import sys,random,collections,numpy as np,gzip,json
import core,numscan as N
def odd(v):
    d=[b-a for a,b in zip(v,v[1:])];return sum(x in(-1,0,1,2) or x%19 in(8,11) for x in d)/len(d)
if __name__=='__main__':
    R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')]
    K=[r for r in R if int(r[5])>=7 and int(r[6])>=5 and odd([int(x) for x in r[13].split()])<=.4]
    print(len(R),'runs;',len(K),'left; margin 0.3+:',sum(float(r[0])>=.3 for r in K),' 0.5+:',sum(float(r[0])>=.5 for r in K))
    for r in K:
        if float(r[0])<.3:break
        print(r[0],r[3],r[4],r[5],r[7][-42:],r[8],r[10],r[11],r[12],'|',r[13][:80],'|',r[14][:170])
    N.init(N.model(sys.argv[2]));g=random.Random(2);T=[]
    for n,s in enumerate(gzip.open(sys.argv[2],'rt',encoding='utf8')):
        if n<60:continue            # not the books the letter model was made from
        if n>110:break
        x=core.enc(' '.join(l[6] for p in json.loads(s)['pages'] for l in p['l']));x=x[(x>0)&(x<24)];T.append(x)
    for L in(8,12,20,40):
        for e in(0,.1):
            c=[]
            for _ in range(300):
                x=g.choice(T);i=g.randrange(len(x)-L);v=[int(a) if g.random()>=e else g.randint(1,23) for a in x[i:i+L]]
                c.append((N.judge(v)[0],odd(v)))
            print(f'planted {L} numbers, {e:.0%} misread: kept and margin 0.3+ {np.mean([m>=.3 and o<=.4 for m,o in c]):.0%}, 0.5+ {np.mean([m>=.5 and o<=.4 for m,o in c]):.0%}')
