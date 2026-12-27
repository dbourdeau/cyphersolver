import re,glob,unicodedata,numpy as np
def cl(t):
    t=t.replace('œ','oe').replace('æ','ae').replace('Œ','oe'); t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn'); return re.sub('[^a-z]','',t)
P=[]
for f in sorted(glob.glob('fr*.txt')):
    s=open(f,encoding='utf8').read(); i=s.find('*** START');s=s[i+90:s.find('*** END')]
    if len(re.findall(r'\b(le|la|et|les|que)\b',s))/max(1,len(s.split()))<.05: print('skip',f); continue
    P.append(cl(s))
hold=P.pop(3); open('hold.txt','w').write(hold[20000:220000]); T='q'.join(P); print(len(T))
x=np.frombuffer(T.encode(),np.uint8).astype(np.int64)-97; N=len(x)
def cnt(k):
    i=sum(x[j:N-k+1+j]*26**(k-1-j) for j in range(k)); return np.bincount(i,minlength=26**k).astype(float)
p=(cnt(1)+1)/(N+26)
for k in (2,3,4,5):       # interpolated Witten-Bell
    c=cnt(k).reshape(-1,26); tot=c.sum(1,keepdims=True); t=(c>0).sum(1,keepdims=True)+0.0
    lo=p.reshape(-1,26) if k>2 else np.tile(p,(26,1))
    lo=np.tile(lo,(26,1)) if k>2 else lo
    lam=np.where(tot>0,tot/(tot+t+1e-9),0); p=(lam*np.where(tot>0,c/np.maximum(tot,1),0)+(1-lam)*lo).ravel()
np.log10(p).astype('float32').tofile('p5.bin'); print(p.reshape(-1,26).sum(1)[:3])
