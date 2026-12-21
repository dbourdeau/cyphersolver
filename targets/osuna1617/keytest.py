"""Compare une transcription chiffrée à un clair connu avec plusieurs clés.
Score = LCS(décodé, clair)/len(décodé) (précision caractères des jetons connus) + couverture.
Témoins : 200 permutations des valeurs de la clé (graine fixe)."""
import sys,re,random,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha())
    return s.replace('v','u').replace('j','i').replace('y','i').replace('z','c').replace('ç','c').replace('h','').replace('ss','s')
def load_key(p):
    k={}
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f=l.rstrip('\n').split('\t')
        if len(f)>=2 and f[1] and f[1]!='?': k[f[0]]=f[1]
    return k
def toks(p):
    out=[]
    for l in open(p,encoding='utf-8'):
        if l.startswith('#'): continue
        out+=l.split()
    return out
def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(prev[j]+1 if x==y else max(prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def score(T,key,plain):
    dec=''.join(norm(key[t]) for t in T if t in key)
    if not dec: return 0,0
    return lcs(dec,plain)/len(dec), sum(1 for t in T if t in key)/len(T)
if __name__=='__main__':
    T=toks(sys.argv[1]); plain=norm(open(sys.argv[2],encoding='utf-8').read().split('\n',1)[1])
    rng=random.Random(20261203)
    for kp in sys.argv[3:]:
        key=load_key(kp); s,cov=score(T,key,plain)
        vals=list(key.values()); ctl=[]
        for i in range(200):
            v=vals[:]; rng.shuffle(v); ctl.append(score(T,dict(zip(key.keys(),v)),plain)[0])
        ctl.sort()
        print(f"{kp.split('/')[-1]:28s} score {s:.3f} couv {cov:.2f} | témoins méd {ctl[100]:.3f} p99 {ctl[197]:.3f} max {ctl[-1]:.3f}")
