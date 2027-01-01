"""Builds the frozen San Luis Potosi table of PR #5680 (three steps), nothing added.
usage: python3 -I -B table.py KEY_FROZEN.tsv values.tsv values_1910.tsv > table_slp.tsv"""
import re,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('~','')); return re.sub('[^a-z]','',s)
BANDS=((0,1334,961),(1341,4722,960),(5407,9999,951))
K={}
for l in open(sys.argv[1],encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if c[0].isdigit() and c[2] in ('syl','word','plural','state_special'): K[int(c[0])]=(norm(c[1]),c[2],'KEY_FROZEN')
conj={int(l.split('\t')[0]) for l in open(sys.argv[1],encoding='utf-8') if l.split('\t')[0].isdigit() and l.split('\t')[2]=='conj'}
for l in open(sys.argv[2],encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if c[0].isdigit() and int(c[0]) not in K and int(c[0]) not in conj and norm(c[1]):
        # 'Durango (state)' -> durango ; 'gasto (1cs), gastar' -> gastar
        n=int(c[0]); w=re.sub(r'\([^)]*\)','',c[1]).split(',')[-1]; K[n]=(norm(w),'syl' if n<=450 else 'word','later')
T={}
for n,(w,k,s) in K.items():
    for lo,hi,d in BANDS:
        if lo<=n+d<=hi and w: T[n+d]=(w,k,s,n)
D=set()
for l in list(open(sys.argv[3],encoding='utf-8'))[1:]:
    g,x,w,n,w86,src,*_=l.rstrip('\n').split('\t')
    if g!='SLP': continue
    x=int(x.rstrip('?')); D.add(x)
    if x not in T:
        assert w86=='-'; T[x]=(norm(w),'word','pair_1910','-')
print('number_1910\tvalue\tkind\tsource\tnumber_1886\tseen_in_1910_pairs')
for x in sorted(T): print(x,*T[x],'yes' if x in D else 'no',sep='\t')
