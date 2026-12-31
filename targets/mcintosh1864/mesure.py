import re,random,sys
KEY=dict(zip('123456789','aeioulmnr'))
def load(f):
    out=[]
    for l in open(f,encoding='utf-8'):
        m=re.match(r'^(p\d+\.L\d+)\t(.*)$',l.rstrip('\n'))
        if not m: continue
        for t in m.group(2).split():
            t=t.replace('[#]','')
            t=re.sub(r'\[(.)\?\]',r'\1',t)
            if t: out.append((m.group(1),t))
    return out
W={w.strip().lower() for w in open('/usr/share/dict/words')}
def ok(w): return w in('a','i') if len(w)==1 else w in W
def dec(t,k): return ''.join(k.get(c,c) for c in t)
def rate(T,k): return sum(ok(dec(t,k)) for t in T)/len(T)
def measure(T,k,label):
    r=random.Random(20261229); ref=rate(T,k); res=[]
    while len(res)<200:
        v=list(k.values()); r.shuffle(v); q=dict(zip(k.keys(),v))
        if q!=k: res.append(rate(T,q))
    print(f'{label}: groupes={len(T)} valides={round(ref*len(T))} taux={ref:.4f} temoins max={max(res):.4f} moy={sum(res)/200:.4f} ecart={ref-max(res):.4f} rang={sum(x>=ref for x in res)+1}/201')
if __name__=='__main__':
    A=load(sys.argv[1]); T=[t for _,t in A]; s=''.join(T)
    print('signes',len(s),'chiffres',sum(c.isdigit() for c in s),'lettres',sum(c.isalpha() for c in s))
    last=None
    for p,t in A:
        if p!=last: print('\n'+p,end=': '); last=p
        d=dec(t,KEY); print(d+('' if ok(d) else '*'),end=' ')
    print('\n(* = absent de web2)')
    best=run=0
    for t in T:
        run=run+1 if ok(dec(t,KEY)) else 0; best=max(best,run)
    print('plus longue suite dans web2:',best)
    measure(T,KEY,'PRINCIPALE')
    measure([t for t in T if any(c.isdigit() for c in t)],KEY,'annexe (groupes avec chiffre)')
