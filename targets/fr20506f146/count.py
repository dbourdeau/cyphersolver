"""Check the word list against key + transcription, and count. usage: count.py [folder]"""
import os,sys,re
H=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def f(*n):
    for x in n:
        if os.path.exists(os.path.join(H,x)): return open(os.path.join(H,x),encoding='utf-8').read()
K={r.split('\t')[0]:r.split('\t')[1] for r in f('cle-figee.tsv','key.tsv').split('\n')[1:] if r}
K['d2']=K['d']
stream=[]
for l in f('transcription.txt').split('\n'):
    if l.strip():
        stream+=['{B}' if x=='B' else K[x] or ('~' if x in '[/' else '{'+x+'}') for x in l.split()[1:]]
stream=''.join(stream)
W=[w for l in f('lecture-mots.txt','reading_words.txt').split('\n') if not l.startswith('#') for w in l.split()]
raw='';C=dict(sure=0,sure_by_sister=0,probable=0,restored=0,unread=0);out=[]
for w in W:
    if w=='|': continue
    if w=='~': raw+='~';continue
    st={'?':'probable','+':'restored','!':'unread','*':'sure_by_sister'}.get(w[0],'sure')
    b=w.lstrip('?+!*') ;r,n=b,b
    m=re.match(r'(\{[^}]+\}|[^={]+)=(.+)$',b)
    if m: r,n=m[1],m[2]
    raw+=r.replace('|','');C[st]+=1;out.append((st,r.replace('|',''),n.replace('|','')))
if raw!=stream:
    i=next((i for i,(a,b) in enumerate(zip(raw,stream)) if a!=b),min(len(raw),len(stream)))
    sys.exit(f'MISMATCH at {i}: {raw[max(0,i-20):i+15]!r} vs {stream[max(0,i-20):i+15]!r}')
t=sum(C.values());S=C['sure']+C['sure_by_sister'];print('word list matches key + transcription');print('cipher words',t,C,f"sure in all {S}, {100*S/t:.1f}%  sure+probable {100*(S+C['probable'])/t:.1f}%")
print(' '.join('…' if s=='unread' else n for s,r,n in out))
