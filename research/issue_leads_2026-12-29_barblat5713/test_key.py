"""Barb. lat. 5713 f. 134r with the key of Meister 1906 pp. 196, 286. Digits copied from the DigiVatLib scan; '?' = blot."""
import collections, os, random, re
K={'9':'a m','7':'e p','5':'i g','3':'o u','4':'re ri','6':'de di','2':'da _','1':'_','0':'so su','8':'c et ro ru',
'83':'f b on un','85':'qua se si','87':'que che tr dr','89':'qui chi el il','69':'al','49':'an','43':'ar','25':'as','67':'en in','47':'er ir','29':'es is',
'23':'ol ul','63':'or ur','45':'os us','00':'do du','02':'la','05':'le li','65':'lo lu','27':'na','01':'ne ni','03':'no nu','09':'ra','07':'sa','04':'ta','06':'te ti','08':'to tu st sc'}
K={k:v.split() for k,v in K.items()}
# clear stretches; signs with a dot (names) end a stretch
S=['04 2 6 1 87','5 29 3 5 85 1 7 9 4 8 87 1 27 08 9 2 02 1 7 3 8 9 1 67 06 05 5 67 06 9 2 87 9 1','03 83 2 85 5',
'69 87 3 1 8 2 9 49 2 49 00 1 85','25 83 03 1 85 5 4 04 9 2 8 1 3 9 5 01 2 8 1 05 06 4 29','8 2 9 1 69 87 5','67 06 67 6 4']
S=[s.split() for s in S]
W=collections.Counter()
for f in ('it-renaissance','it-nunziature'):
    W.update(re.findall(r'[a-zàèéìòù]+',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lang/corpora',f+'.txt'),encoding='utf8',errors='ignore').read().lower()))
V={w.replace('v','u') for w,n in W.items() if n>=20 and len(w)>=5}; P={w[:i] for w in V for i in range(1,len(w)+1)}
def words(k):
    best={}
    for si,s in enumerate(S):
        for i in range(len(s)):
            st=[('',i)]
            while st:
                t,j=st.pop()
                if t in V and j-i>=3 and len(t)>len(best.get((si,i),'')): best[si,i]=t
                if j<len(s):
                    for v in k[s[j]]:
                        for u in ((t+('' if v=='_' else v)),)+((t+v[1:],) if t and v[0]==t[-1] and len(v)>1 else ()):
                            if u=='' or u in P: st.append((u,j+1))
    return best
b=words(K); print(sorted(set(b.values()),key=len,reverse=True)); score=lambda b:sum(len(w) for w in b.values() if len(w)>=7)
r=score(b); random.seed(1); one=[k for k in K if k!='1']; c=[]
for _ in range(500):
    v=[K[k] for k in one]; random.shuffle(v); c.append(score(words({**dict(zip(one,v)),'1':['_']})))
print('letters in words of 7+:',r,'shuffled max',max(c),'mean',sum(c)/len(c),'>=',sum(x>=r for x in c),'of',len(c))
