"""Play march_full.json (Charles Hess, "Lincoln's Funeral March", 1865) with recordings of a Steinway B grand
(Versilian Community Sample Library, CC0 1.0). Notes are the print's; tempo, balance and room are our choice.
/usr/bin/python3 piano.py march_full.json SAMPLE_DIR OUT.wav"""
import numpy as np, json, sys, pathlib, wave
from fractions import Fraction as Q
SR=44100; BPM=60; rng=np.random.default_rng(1865)
SEMI={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(s):
    i=1; a=0
    while s[i] in '#b': a+=1 if s[i]=='#' else -1; i+=1
    return SEMI[s[0]]+a+12*(int(s[i:])+1)
files={}
for p in pathlib.Path(sys.argv[2]).glob('*.wav'):
    _,_,_,n,v,_=p.stem.split('_'); files[midi(n),int(v[2:])]=p
cache={}
def rd(p):
    b=p.read_bytes(); i=b.index(b'fmt ')+8; ch=int.from_bytes(b[i+2:i+4],'little'); bits=int.from_bytes(b[i+14:i+16],'little'); sr=int.from_bytes(b[i+4:i+8],'little')
    k=b.index(b'data'); n=int.from_bytes(b[k+4:k+8],'little'); r=np.frombuffer(b[k+8:k+8+n//(bits//8*ch)*(bits//8*ch)],np.uint8).reshape(-1,bits//8)
    x=np.zeros((len(r),4),np.uint8); x[:,4-bits//8:]=r; a=x.view('<i4').reshape(-1,ch)/2**31; assert sr==SR
    m=np.abs(a).max(1); on=np.argmax(m>.02*m.max()); return a[max(0,on-60):on+SR*9]
def samp(m,l):
    if (m,l) not in cache: cache[m,l]=rd(files[m,l])
    return cache[m,l]
keys=sorted({k for k,_ in files})
def note(m,dur,vel,damp):
    b=min(keys,key=lambda k:abs(k-m)); l=2 if vel<.42 else 3 if vel<.7 else 4; s=samp(b,l); rate=2**((m-b)/12)
    n=int(min((dur+damp*4)*SR,(len(s)-2)/rate)); t=np.arange(n)*rate; i=t.astype(int); f=(t-i)[:,None]; y=s[i]*(1-f)+s[i+1]*f
    e=np.ones(n); k=int(dur*SR)
    if k<n: e[k:]=np.exp(-np.arange(n-k)/(damp*SR))
    e[-min(n,400):]*=np.linspace(1,0,min(n,400)); return y*e[:,None]*vel**1.6
J=json.load(open(sys.argv[1])); bars=J['bars']; NB=len(bars)
# 1. every stroke: (beat, length in beats, midi, staff, top note?, grace?); ties joined, a note shared by two voices struck once
ev={}; ntie=0
for i,b in enumerate(bars):
    for v in b['voices']:
        pos=Q(4*i); gr=[]
        for ns,l,o in v['notes']:
            l=Q(l)*4
            if l==0: gr.append(ns); continue
            for k,g in enumerate(gr):
                for x in g: ev[v['staff'],midi(x),pos,'g',k-len(gr)]=[Q(0),False,v.get('voice',1)]
            gr=[]; tn=o.get('tie_notes') or (ns if o.get('tie') else [])
            for x in ns:
                k=(v['staff'],midi(x),pos)
                if k not in ev or ev[k][0]<l: ev[k]=[l,x in tn or (k in ev and ev[k][1]),min(v.get('voice',1),ev[k][2] if k in ev else 9)]
            pos+=l
        assert pos==4*i+4,(b['n'],pos)
E=[]; done=set()
for k in sorted((k for k in ev if len(k)==3),key=lambda k:k[2]):
    if k in done: continue
    st,m,p=k; L=ev[k][0]; t=ev[k][1]
    while t:
        n=(st,m,p+L); assert n in ev,('tie without a second note',k); done.add(n); ntie+=1; t=ev[n][1]; L+=ev[n][0]
    E.append([p,L,m,st,ev[k][2],0])
for k in ev:
    if len(k)==5: E.append([k[2],Q(1,8),k[1],k[0],ev[k][2],k[4]])
top={}
for p,L,m,st,vo,g in E:
    if st=='RH' and not g: top[p]=max(top.get(p,0),m)
# 2. loudness over the beats: printed marks, crescendos that run to the next mark, hairpins
D={'pp':.29,'p':.39,'f':.66,'ff':.82}
marks=[]; cres=[]; hair=[]
for i,b in enumerate(bars):
    o=4*i; ds=[(1.0,b['dyn'])] if b.get('dyn') else []; ds+=[tuple(x) for x in b.get('dyn_events') or []]
    marks+=[(o+x-1,D[d]) for x,d in ds]; tx=(b.get('text') or '').lower(); tb=o+(b.get('text_beat') or 1)-1
    if 'dolce' in tx: marks.append((tb,.43))
    if 'cres' in tx: cres.append(tb)
    hair+=[(h,o+x-1,o+y-1) for h,x,y in b.get('hairpins') or []]
marks=sorted(dict(marks).items())
def level(p):
    p=float(p); a=[x for x in marks if x[0]<=p+1e-6][-1]; nx=[x for x in marks if x[0]>p+1e-6]; v=a[1]
    c=[x for x in cres if a[0]<=x<=p]
    if c and nx:
        z=nx[0]; goal=max(z[1],a[1]+.20); v=a[1]+(goal-a[1])*(p-c[0])/(z[0]-c[0])
    for h,x,y in hair:
        if x<=p<=y: f=(p-x)/(y-x); v+=.09*(f if h=='<' else 1-f)
        elif h=='<' and y<p<=y+.3: v+=.09
    return min(v,.92)
# 3. time over the beats: a slow march; poco rall., a tempo, a wider close; the song of the middle part moves on a little
rate=[]
for i,b in enumerate(bars):
    for q in range(4):
        r=1.0 if not 24<=i<56 else .95
        if 'rall' in (b.get('text') or '').lower(): r*=1+.07*(q+1)
        if i==79 or i==81: r*=1.05
        if i==82: r*=1.06+.05*q
        if i==83: r*=1.22
        if i in(7,23,31,39,47,55,63,71) and q==3: r*=1.05
        rate.append(r)
beat=np.concatenate([[.5],.5+np.cumsum(np.array(rate)*60/BPM)])
def at(p):
    p=float(p); i=min(int(p),len(rate)-1); return beat[i]+(p-i)*(beat[i+1]-beat[i])
ped=[(4*i+x-1,4*i+y-1) for i,b in enumerate(bars) for x,y in b.get('ped') or []]
out=np.zeros((int((beat[-1]+4)*SR),2)); cnt=0
for p,L,m,st,vo,g in sorted(E,key=lambda e:(e[0],e[2])):
    bar=int(p//4); trio=24<=bar<56; s=at(p); e=at(p+L); istop=st=='RH' and not g and top.get(p)==m and vo==1
    v=level(p)*(1.04 if p%4==0 else 1.)*rng.uniform(.965,1.035)
    v*=(1.20 if trio else 1.10) if istop else (.66 if trio and st=='LH' and p%4 not in(0,2) else .80)
    if g: s=max(0,s+.095*g); e=s+.12; v*=.8
    else:
        if L>=Q(1,2): e=s+(e-s)*(.985 if trio else .95)
        for a,z in ped:
            if a-1e-6<=float(p)<z: e=max(e,at(z)-.03)
    s+=(0 if istop else .005)+rng.normal(0,.0035); y=note(m,max(e-s,.08),min(1,v),.085 if m<60 else .065)
    k=max(0,int(s*SR)); n=min(len(y),len(out)-k); out[k:k+n]+=y[:n]; cnt+=1
print(NB,'bars,',cnt,'strokes,',ntie,'tied notes held,',sum(1 for x in E if x[5]),'grace notes')
n=int(1.9*SR); t=np.arange(n)/SR; ir=np.zeros((n,2))    # a hall of modest size
for c in(0,1):
    x=rng.normal(0,1,n)*np.exp(-t*3.9); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); X*=1/(1+(f/2600)**2)*(f/(f+160)); x=np.fft.irfft(X,n); x[:int(.018*SR)]=0; ir[:,c]=x/np.sqrt((x**2).sum())
N=2**int(np.ceil(np.log2(len(out)+n))); wet=np.stack([np.fft.irfft(np.fft.rfft(out[:,c],N)*np.fft.rfft(ir[:,c],N),N)[:len(out)] for c in(0,1)],1)
mix=out+.24*wet; mix*=.86/np.abs(mix).max(); e=int(2.5*SR); mix[-e:]*=np.linspace(1,0,e)[:,None]
with wave.open(sys.argv[3],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print(round(len(mix)/SR,1),'s; peak',abs(mix).max().round(2))
json.dump([[float(e[0]),float(e[1]),e[2],e[3],e[5],float(at(e[0]))] for e in E],open(sys.argv[3]+'.events.json','w'))
