# per book: rows decoded with next-consonant key against the average control key; prints books with an excess
import sys,collections
P,D,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
d={l.split('\t')[0]:l.split('\t') for l in open(D,encoding='utf8')}
a=collections.defaultdict(list);c=collections.Counter();K=set()
for l in open(P,encoding='utf8'):
    r=l.rstrip('\n').split('\t')
    if r[4]=='vowel+1': a[r[0]].append((int(r[9]) if r[9].lstrip('-').isdigit() else 0,r[3],r[-1]))
    elif r[5]=='0': c[r[0]]+=1;K.add(r[4])
R=sorted(((len(v)+1)/(c[k]/max(len(K),1)+1),k) for k,v in a.items())[::-1]
for s,k in R[:n]: print('%.1f'%s,len(a[k]),c[k],d[k][2][-34:],d[k][3],'|',' ; '.join(x[1]+':'+x[2][:34] for x in sorted(a[k],reverse=True)[:5]))
