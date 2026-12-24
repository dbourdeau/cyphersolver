import re,random,math,sys,unicodedata
from collections import Counter
K={}
for l in open('key_f4.tsv',encoding='utf8'):
    if l[0]!='#':
        a,b=l.rstrip('\n').split('\t')
        for n in b.split(): K[int(n)]=a
N={'SUN':'König in Schweden','@X':'König in Dennemarck','@O':'Reichs Cantzlar','KEY':'null, or Käyser?','LOOPX':'LOOPX: null, or Käyser?','@VIIIIp':'VIIII','@XXI':'XXI','@XXIII':'XXIII','--':'...'}
seq={}
for l in open('f73_f150_ciphertext.txt',encoding='utf8'):
    if l[0]=='#': continue
    if l[0]=='P': p={'1':'f. 73','2':'f. 73 postscript','3':'f. 150'}[l[1]]; print('\n=='+l.strip(),end=' '); continue
    for t in l.split():
        a=t.replace('?','').split('/')
        if a[0].isdigit():
            r=[K[int(x)] if int(x)<=90 else ' | ' for x in a]
            if int(a[0])<=90: seq.setdefault(p,[]).append(int(a[0]))
            print(r[0] if len(set(r))==1 else '['+'/'.join(r)+']',end='')
        elif t in N: print(' <'+N[t]+'> ',end='')
        else: print(' | ',end='')
print()
if len(sys.argv)>1:
    s=unicodedata.normalize('NFKD',open(sys.argv[1],encoding='utf8',errors='ignore').read().lower())
    s=re.sub('[^a-z]','',s.replace('ſ','s').replace('v','u').replace('j','i'))
    c3=Counter(s[i:i+3] for i in range(len(s)-2));c2=Counter(s[i:i+2] for i in range(len(s)-2))
    for p,q in seq.items():
        def sc(k):
            t=''.join(k[n] for n in q);return sum(math.log((c3[t[i:i+3]]+.1)/(c2[t[i:i+2]]+2.6)) for i in range(len(t)-2))/(len(t)-2)
        T=sc(K);random.seed(1675);v=list(K.values());R=[]
        for _ in range(5000):
            random.shuffle(v);R.append(sc(dict(zip(range(1,91),v))))
        print(p,len(q),f'letter groups: true {T:.3f} best shuffled {max(R):.3f} mean {sum(R)/5000:.3f} keys>=true {sum(x>=T for x in R)}/5000')
