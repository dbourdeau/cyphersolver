"""Decode ct68_marks with the frozen table + the values listed, segment by a Spanish lexicon, against 200 value-shuffled keys."""
import sys,json,random,re,unicodedata
import os; os.chdir(os.path.dirname(os.path.abspath(__file__))); R=os.path.abspath('../..'); sys.path[:0]=[R+'/docs',R]
import _check_reading as cr
lex={''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c)) for w in cr.lexicon('es')}
W={w for w in lex if len(w)>=4}
K={}
for l in open('keyM.tsv',encoding='utf8'):
    if l[0]!='#' and l.strip(): a,b=l.split('\t');K[a]=b.strip()
B=dict(K); B.update({'57':'li','64':'ha','63':'he','62':'hi','31':'jo','19':'fa','81':'vi','77':'pi','89':'yu'})
N=dict(B); N.update({'67':'qui','95':'ru','30':'ju'})
L={'x':'a','2':'a','3':'e','p':'e','r':'o','n':'u','∂':'y','∆':'n','∇':'i','b':'z'}
def dec(t,K,marks):
    m=re.fullmatch(r"([+&]?)([^\s+&^°.~v_='?]+)([\^°.+~v_='?]*)",t)
    if not m: return '#'
    p,c,s=m.groups()
    if '_' in s: return '#'
    v=L.get(c) or K.get(c)
    if v is None: return '#'
    if not marks: return v
    if 'v' in s and v[0]=='d': v='z'+{'i':'i','o':'e'}.get(v[1:],v[1:])
    if '~' in s and v[0]=='l': v='l'+v
    if p: v=v[0]+{'+':'r','&':'l'}[p]+v[1:]
    for a,b in (('^','n'),('+','l'),("'",'m'),('.','r'),('°','s')):
        if a in s: v+=b
    return v
T=[l.split('\t')[1].split() for l in open('texts/ct68_marks.txt',encoding='utf8') if l[0]=='L']
T=[x for l in T for x in l]
def cov(K,marks):
    s=''.join(dec(t,K,marks) for t in T); n=sum(c!='#' for c in s)
    best=[0]*(len(s)+1)
    for i in range(1,len(s)+1):
        best[i]=best[i-1]
        for k in range(4,15):
            if i>=k and s[i-k:i] in W: best[i]=max(best[i],best[i-k]+k)
    return best[-1]/n
print('groups',len(T))
for nm,KK,mk in (('b28 key, no marks',B,0),('b28 key, marks',B,1),('new key, marks',N,1)):
    real=cov(KK,mk); rnd=random.Random(1593); c=[]
    for _ in range(200):
        ks=list(KK); vs=[KK[k] for k in ks]; rnd.shuffle(vs); c.append(cov(dict(zip(ks,vs)),mk))
    print(nm,'%.3f'%real,'shuffled mean %.3f max %.3f'%(sum(c)/200,max(c)))
