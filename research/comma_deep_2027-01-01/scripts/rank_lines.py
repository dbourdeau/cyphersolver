"""Rank lines.tsv. usage: rank_lines.py out_prefix lines.tsv [lines.tsv ...]
<prefix>_books.tsv  per book and key: how strongly the book's odd lines decipher with that key, as a tail share of the same figure over all books (wrong keys show what chance gives)
<prefix>_lines.tsv  odd lines ranked by oddness, clean surroundings, place on the page, and letters that vowel ciphers leave behind"""
import sys,collections,math,re,unicodedata
pre,*fs=sys.argv[1:];R=[]
def clean(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c));L=[c for c in t if 'a'<=c<='z'];n=len(L)
    if n<7:return False
    cu=collections.Counter(L);return max(cu.values())/n<=.3 and len(cu)>=5 and sum(c in 'ixuclm' for c in L)/n<=.7 and not re.search(r'(.)\1\1',t)
N=0
for f in fs:
    for l in open(f,encoding='utf8'):
        r=l.rstrip('\n').split('\t');N+=1
        if float(r[8])>=2 and float(r[9])<=1.3 and float(r[12])<=1.9 and clean(r[22]):R.append(r)   # both lists below ask at least this much
S=collections.defaultdict(float);X=collections.defaultdict(list)
for r in R:
    z,nb,g,bn=float(r[8]),float(r[9]),float(r[14]),float(r[12])
    if r[13]=='-' or z<2 or nb>1.3 or bn>1.9 or not clean(r[22]):continue
    k=(r[3],r[13]);v=max(0,g-9)*min(z,8)/8;S[k]+=min(v,25);X[k].append((v,r))
by=collections.defaultdict(list)
for (m,k),v in S.items():by[k].append(v)
for k in by:by[k].sort()
import bisect
bk=[]
for (m,k),v in S.items():
    a=by[k];bk.append((round(v,1),round(math.log10((len(a)-bisect.bisect_left(a,v))/32763.),2),k,m))
# excess over the same book's other keys
tot=collections.defaultdict(list)
for v,p,k,m in bk:tot[m].append(v)
O=[]
for v,p,k,m in bk:
    o=sorted(tot[m],reverse=True);o.remove(v);ref=o[0] if o else 0
    O.append((round((v-ref)/math.sqrt(v+ref+20),2),v,ref,p,k,m))
O.sort(reverse=True)
with open(pre+'_books.tsv','w',encoding='utf8') as f:
    for e,v,ref,p,k,m in O[:4000]:
        L=sorted(X[m,k],key=lambda a:-a[0]);r=L[0][1];f.write('\t'.join(map(str,(e,v,ref,p,k,len(L),r[0],r[1],r[2],m,' || '.join(f'{q[4]} {q[22][:70]} > {q[23][:70]}' for _,q in L[:3]))))+'\n')
c=collections.Counter();n=0
for o in O:
    if o[0]>=2:c['control' if o[4].startswith('ctl') else 'real']+=1
print('books with excess >=2:',dict(c),'(20 wrong keys, %d real)'%len({k for k in by if not k.startswith('ctl')}))
RARE=set('bfkpxhyzg');P=[]
for r in R:
    z,nb,bad,bn=float(r[8]),float(r[9]),int(r[11]),float(r[12]);t=''.join(c for c in unicodedata.normalize('NFD',r[22].lower()) if not unicodedata.combining(c));L=[c for c in t if 'a'<=c<='z'];n=len(L)
    if n<9 or z<3 or nb>1. or bn>1.5:continue
    cu=collections.Counter(L)
    if not clean(r[22]) or max(cu.values())/n>.34 or len(cu)<6 or sum(c in 'ixuclm' for c in L)/n>.75 or sum(ord(c)>0x36f and c.isalpha() and not 'ꜰ'<=c<='ꟿ' for c in t)/max(len(t),1)>.25 or sum(c.isdigit() for c in t)/len(t)>.15 or sum(c.isupper() for c in r[22])/n>.4:continue
    rare=sum(c in RARE for c in L)/n;hot=len(set(r[6])&set('BEIAML'))
    P.append((round(min(z,16)*(rare+.12)*min(n,40)**.5*(1+.25*hot)*(1.3-nb*.5),2),r))
P.sort(key=lambda a:-a[0]);per=collections.Counter();n=0
with open(pre+'_lines.tsv','w',encoding='utf8') as f:
    for s,r in P:
        per[r[3]]+=1
        if per[r[3]]<=12:f.write('\t'.join(map(str,(s,*r)))+'\n');n+=1
print(N,'rows; lines kept',n,'of',len(P),'in',len(per),'books')
