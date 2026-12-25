import re,sys,unicodedata,random,math
from collections import Counter,defaultdict
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',s)
def cipher(T,f='transcriptions/groupes.txt'):
    r=[]
    for l in open(f):
        p=l.split()
        if p and p[0].split('.')[0]==T:
            for k,x in enumerate(p[1:]):
                clear_date = T=='T2' and p[0]=='T2.01' and x=='27'  # "Con fecha 27", date in clear
                if re.fullmatch(r'\d\d',x) and not clear_date: r.append(x)
                elif re.fullmatch('[^\\d()+]+',x): r+=list(norm(x))
    return r
SIG={'C1.05','C3.14'}
def clear(C,f='transcriptions/clairs.txt'):
    s=''
    for l in open(f):
        i,_,t=l.strip().partition(' ')
        if i.split('.')[0]==C and i not in SIG: s+=t.replace('= Pacheco.','')
    return norm(s)
def align(x,y,cost,gap=1.0):
    n,m=len(x),len(y);D=[[0]*(m+1) for _ in range(n+1)];B=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):D[i][0]=i*gap;B[i][0]=1
    for j in range(1,m+1):D[0][j]=j*gap;B[0][j]=2
    for i in range(1,n+1):
        for j in range(1,m+1):
            D[i][j],B[i][j]=min((D[i-1][j-1]+cost(x[i-1],y[j-1]),0),(D[i-1][j]+gap,1),(D[i][j-1]+gap,2))
    i,j,o=n,m,[]
    while i or j:
        b=B[i][j]
        if b==0:i-=1;j-=1;o.append((x[i],y[j]))
        elif b==1:i-=1;o.append((x[i],None))
        else:j-=1;o.append((None,y[j]))
    return D[n][m],o[::-1]
def train(TS,iters=12):
    P=[(cipher('T'+t),clear('C'+t)) for t in TS];cnt=None
    for _ in range(iters):
        def cost(a,b):
            if not a.isdigit(): return 0 if a==b else 2
            if cnt is None: return .4
            s=sum(cnt[a].values()); return .9*(1-cnt[a][b]/s) if s else .45
        al=[align(x,y,cost)[1] for x,y in P]
        new=defaultdict(Counter)
        for o in al:
            for a,b in o:
                if a and a.isdigit() and b:new[a][b]+=1
        if new==cnt:break
        cnt=new
    return cnt,al
def majority(cnt):
    k={}
    for a,c in cnt.items():
        m=c.most_common(2)
        if len(m)==1 or m[0][1]>m[1][1]:k[a]=m[0][0]
    return k
def score(key,x,y):
    dec=[(a,key.get(a,'?') if a.isdigit() else a) for a in x]
    _,o=align(dec,y,lambda a,b:0 if a[1]==b else 1)
    nb=[(a,b) for a,b in o if a and a[0].isdigit()]
    return sum(a[1]==b for a,b in nb),len(nb),sum(a[1]!='?' for a,b in nb),o
def show(o):
    for k in range(0,len(o),24):
        print(' '.join(f'{(a or "--"):>2}' for a,b in o[k:k+24]));print(' '.join(f'{(b or "-"):>2}' for a,b in o[k:k+24]))
if __name__=='__main__':
    if sys.argv[1]=='train':
        cnt,al=train('124')
        k=majority(cnt)
        with open(sys.argv[2],'x') as f:
            f.write('code\tvalue\tpairs\tother\n')
            for a in sorted(cnt):
                f.write(f"{a}\t{k.get(a,'')}\t{cnt[a][k[a]] if a in k else 0}\t{' '.join(f'{l}:{n}' for l,n in cnt[a].most_common() if l!=k.get(a))}\n")
        for o in al:show(o);print()
    else:
        key={p[0]:p[1] for p in (l.rstrip('\n').split('\t') for l in open(sys.argv[2])) if p[0]!='code' and p[1]}
        x,y=cipher('T3'),clear('C3');h,n,c,o=score(key,x,y)
        print(f'numbers {n} covered {c} ({c/n:.3f}) correct {h} score {h/n:.3f} on covered {h/c:.3f}')
        r=random.Random(11800);ks=sorted(key);v=[key[a] for a in ks];S=[]
        for _ in range(2000):
            r.shuffle(v);S.append(score(dict(zip(ks,v)),x,y)[0]/n)
        print(f'controls 2000 mean {sum(S)/2000:.3f} best {max(S):.3f}')
        print('PASS' if h/n>=.85 and h/n>=max(S)+.30 else 'FAIL')
        print('missing',Counter(a[0] for a,b in o if a and a[1]=='?'))
        print('mismatches',[(a[0],a[1],b) for a,b in o if a and a[0].isdigit() and a[1]!=b and a[1]!='?'])
        print(''.join(a[1] if a else '' for a,b in o))
