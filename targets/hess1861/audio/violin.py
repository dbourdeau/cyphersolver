"""Play Charles Hess's "Sarabande for the Violin" (1861) from music_hess1861.tsv with real solo-violin recordings
(VSCO 2 Community Edition, Sam Gossner / Versilian Studios, CC0 1.0). Pitches and lengths are the page's; tempo, bowing, loudness and room are our choice.
/usr/bin/python3 violin.py MUSIC.tsv SAMPLE_DIR OUT.wav"""
import numpy as np, wave, sys, re, pathlib
SR=44100; BPM=60; rng=np.random.default_rng(1861)
SEMI={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
midi=lambda s:SEMI[s[0]]+12*(int(s[-1])+1)
LEN={'h':2.,'q':1.,'e':.5,'s':.25,'t':.125}
def load(p):
    w=wave.open(str(p)); a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())/32768.
    m=np.abs(a).max(1); r=np.sqrt(np.convolve(m**2,np.ones(441)/441,'same')); pk=np.percentile(r,90); on=np.argmax(r>.25*pk)   # the bow has caught the string
    return a[max(0,on-int(.02*SR)):]/pk
bank={}
for p in pathlib.Path(sys.argv[2]).glob('LLVln_ArcoVib_*.wav'):
    _,_,n,d=p.stem.split('_'); m=midi(n)
    if 55<=m<=88: bank[m,d]=load(p)
def note(m,dur,loud,first):
    b=min({k for k,_ in bank},key=lambda k:abs(k-m)); mix=np.clip((loud-.35)/.5,0,1); rate=2**((m-b+rng.normal(0,.025))/12)
    n=int(dur*SR); t=(np.arange(n)+(0 if first else int(.05*SR)))*rate; i=t.astype(int); f=(t-i)[:,None]; y=0
    for d,g in (('p',np.sqrt(1-mix)),('f',np.sqrt(mix))):
        s=bank[b,d]; j=np.minimum(i,len(s)-2); y=y+g*(s[j]*(1-f)+s[j+1]*f)
    return y*loud
def events(path):
    T=0.
    for l in open(path):
        if l[0] in '#s': continue
        st,bar,word,notes=l.rstrip('\n').split('\t'); pos=0.; g=[]
        for tok in notes.split():
            gr=tok[0]=='('; tok=tok.strip('()'); p,x=tok.split(':'); dots=x.count('.'); b=LEN[x[0]]*(2-.5**dots)
            if gr: g.append(p); continue
            yield int(bar),pos,b,p,g; g=[]; pos+=b
        if g: yield int(bar),pos,0,None,g
        if abs(pos-4)>1e-6: print('bar',bar,'has',pos,'beats as written')
ev=list(events(sys.argv[1])); nb=max(e[0] for e in ev)
# time map: each bar breathes a little; the end broadens
q=60/BPM; lens=[max(4.,sum(e[2] for e in ev if e[0]==b)) for b in range(1,nb+1)]; barq=[q*(1.0 if b not in (15,20) else 1.10)*(1.18 if b==nb else 1) for b in range(1,nb+1)]
t0=np.concatenate([[.35],.35+np.cumsum([l*k for l,k in zip(lens,barq)])])
phr=[.62]*3+[.52,.6,.62,.66,.5]+[.68,.62,.55,.58,.66,.6,.52]+[.56,.7,.6,.62,.72,.55]
out=np.zeros((int((t0[-1]+4)*SR),2))
def put(at,y,fi,fo):
    n=len(y); a=int(fi*SR); r=int(fo*SR); e=np.ones(n); a=min(a,n//2); r=min(r,n-a)
    e[:a]=np.sin(np.linspace(0,np.pi/2,a))**2; e[n-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2; s=int(at*SR); out[s:s+n]+=y*e[:,None]
prev_end=-9; prev_p=None
for bar,pos,b,p,g in ev:
    k=barq[bar-1]; at=t0[bar-1]+pos*k; lo=phr[bar-1]; gl=.085
    acc=1.12 if pos in(0,2) else 1.
    for j,x in enumerate(g):                                     # tiny notes: just before the beat, lightly
        s=at-(len(g)-j)*gl if p else at-.02+j*gl
        put(s,note(midi(x),gl+.05,lo*.72,j==0),.012,.045)
    if p in(None,'r'): prev_p=None; continue
    d=b*k; leg=prev_p is not None and prev_p!=p and pos not in(0,2) and not g
    h=rng.normal(0,.006); ov=.045 if d>.2 else .03
    dur=d+ov if d<1.2*q else d+.02
    y=note(midi(p),dur,lo*acc*rng.uniform(.96,1.04)*(1+.10*(midi(p)-72)/12),not leg)
    if d>.6*q: n=len(y); y=y*(1+.16*np.sin(np.pi*np.linspace(0,1,n))-.08)[:,None]   # bow swell on long notes
    put(at+h,y,.03 if leg else .012,ov+.03 if d<.6*q else .11); prev_p=p
# a wooden parlour room: early echoes and a 1.1 s tail
n=int(1.3*SR); t=np.arange(n)/SR; ir=np.zeros((n,2))
for c in (0,1):
    x=rng.normal(0,1,n)*np.exp(-t*6.0); X=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/SR); X*=1/(1+(fr/3200)**2)*(fr/(fr+180)); x=np.fft.irfft(X,n); x[:int(.012*SR)]=0; ir[:,c]=x/np.sqrt((x**2).sum())
    for ms,gg in ((11+3*c,.30),(19-2*c,.22),(29+4*c,.17),(43-3*c,.12)): ir[int(ms*SR/1000),c]+=gg
N=2**int(np.ceil(np.log2(len(out)+n))); wet=np.stack([np.fft.irfft(np.fft.rfft(out[:,c],N)*np.fft.rfft(ir[:,c],N),N)[:len(out)] for c in(0,1)],1)
mid=out.mean(1,keepdims=True); mixd=.35*out+.65*mid+.30*wet
F=np.fft.rfftfreq(len(mixd),1/SR); eq=1/(1+(F/11000)**4)*(F/(F+60)); mixd=np.stack([np.fft.irfft(np.fft.rfft(mixd[:,c])*eq,len(mixd)) for c in(0,1)],1)
mixd*=.84/np.abs(mixd).max(); e=int(2*SR); mixd[-e:]*=np.linspace(1,0,e)[:,None]
with wave.open(sys.argv[3],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mixd*32767).astype('<i2').tobytes())
print(len([e for e in ev if e[3] not in(None,'r')]),'full notes,',sum(len(e[4]) for e in ev),'tiny notes,',round(len(mixd)/SR,1),'s')
