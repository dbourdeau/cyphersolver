"""Replay of the two measures (standard library only; run: python3 -I replay_osuna.py).
Checks the frozen hashes of SHA256SUMS for the key, transcription and script files, then re-runs
keytest.py (200 shuffled keys, seed 20261203). It replays the measures of 19 Dec 2026; it is not a new one."""
import hashlib,os,sys,random
d=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,d)
import keytest as K
FROZEN=['K_A1617_partial.tsv','K_A1618.tsv','T_019_cipher.txt','T_020_clear.txt','T_017_cipher.txt','T_018_gloss.txt','keytest.py']
sums=dict(l.split()[::-1] for l in open(os.path.join(d,'SHA256SUMS')) if l.strip())
for f in FROZEN:
    h=hashlib.sha256(open(os.path.join(d,f),'rb').read()).hexdigest()
    print(('OK  ' if h==sums[f] else 'BAD ')+f)
    if h!=sums[f]: sys.exit(1)
def run(cipher,clear,keyf):
    T=K.toks(os.path.join(d,cipher)); plain=K.norm(open(os.path.join(d,clear),encoding='utf-8').read().split('\n',1)[1])
    key=K.load_key(os.path.join(d,keyf)); s,cov=K.score(T,key,plain)
    rng=random.Random(20261203); vals=list(key.values()); ctl=[]
    for i in range(200):
        v=vals[:]; rng.shuffle(v); ctl.append(K.score(T,dict(zip(key.keys(),v)),plain)[0])
    ctl.sort(); thr=max(0.85,ctl[-1]+0.30)
    print(f'{keyf} on {cipher}: characters {s:.3f} coverage {cov:.2f} | witnesses median {ctl[100]:.3f} max {ctl[-1]:.3f} | threshold {thr:.3f} -> {"MET" if s>=thr else "NOT MET"}')
run('T_019_cipher.txt','T_020_clear.txt','K_A1617_partial.tsv')
run('T_017_cipher.txt','T_018_gloss.txt','K_A1618.tsv')
