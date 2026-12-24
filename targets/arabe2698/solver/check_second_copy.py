# Check of the published key on transcription_second.txt, a copy of the signs made in another session before the key
# was known. Main letters of ../key.tsv, no repairs: how many signs fall inside words of a list drawn from the reading and
# the clear pages, against keys with the letters shuffled and texts with the signs shuffled.
import sys, random; sys.stdout.reconfigure(encoding='utf8')
K={l.split('\t')[0]:l.split('\t')[1] for l in open('../key.tsv',encoding='utf8') if l[0]!='#'}
K['c']=K['C']; K['x']=K['X']   # two shapes the second copy kept apart
lines=[l.split() for l in open('../transcription_second.txt',encoding='utf8').read().strip().split('\n')]
for l in lines: print(''.join(K.get(c,c) for c in l))
sig=[c for l in lines for c in l if c!='/']
# words of the reading and of the clear pages, 3+ letters
W='وحرف نار هوا وما وحرفتراب وتراب تراب حرف وكسرهم كسر اربع اربعه اخري الاعوان الاسم اسم القسم الميزان واليوم والساعه والكوكب التركيب الطبيعي فاكتمه ثم خذ منه سطر واحد فهي وهي وهوا'.split()
def cov(k):
    t=''.join(k.get(c,'?') for c in sig); m=[0]*len(t)
    for w in W:
        if len(w)<3: continue
        i=t.find(w)
        while i>=0:
            for j in range(i,i+len(w)): m[j]=1
            i=t.find(w,i+1)
    return sum(m)
def longest(k,t0='نار وحرف هوا وحرف ما وحرف تراب وكسرهم'.replace(' ','')):
    t=''.join(k.get(c,'?') for c in sig); return max(L for L in range(len(t0)+1) if any(t0[a:a+L] in t for a in range(len(t0)-L+1)))
print('signs',len(sig),'covered by listed words, exact:',cov(K),'longest exact run of the four-elements sentence:',longest(K))
random.seed(1); ks=list(K); vs=list(K.values()); c=[];l=[]
for _ in range(20000):
    random.shuffle(vs); k=dict(zip(ks,vs)); c.append(cov(k)); l.append(longest(k))
print('20000 shuffled keys: best covered',max(c),'mean',round(sum(c)/len(c),1),'longest run',max(l))
# same key on the signs in shuffled order
b=[]
for _ in range(5000):
    s2=sig[:]; random.shuffle(s2); sig,keep=s2,sig; b.append(cov(K)); sig=keep
print('5000 shuffled texts, true key: best covered',max(b),'mean',round(sum(b)/len(b),1))
