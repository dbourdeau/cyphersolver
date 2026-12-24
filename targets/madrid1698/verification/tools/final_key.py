# Made after the test: key.tsv from all pages, and decryption/letter.txt (key output, line by line).
import re,sys,collections
T=sys.argv[1]; c=collections.defaultdict(collections.Counter)
L=open(T+'/transcription/letter.txt',encoding='utf-8').read().split('\n')
nz=lambda x:{'v':'u','j':'i'}.get(x,x); P=re.compile(r'\{([^=}]*)=\s*([^}]*)\}')
for l in L:
    if l[:1]=='#':continue
    for a,b in P.findall(l):
        for n,g in zip(a.split(),b.strip()):
            if g!='.':c[n.rstrip('?')][nz(g)]+=1
FIX={'37':('k','letter above it re-read at high zoom as k; first copy had i, by the sense'),'72':('k','letter above it re-read at high zoom as k; first copy had l, by the sense')}
key={}
with open(T+'/key.tsv','w') as f:
    f.write('number\tletter\tplaces\tother_letters_above\tgrade\tnote\n')
    for n in sorted(c,key=int):
        m=c[n].most_common(); v=m[0][0]; note=''
        if n in FIX: v,note=FIX[n]
        if v=='-': note='no letter: a dash stands above it'
        if n=='4' : continue
        key[n]=v
        f.write(f"{n}\t{v}\t{sum(c[n].values())}\t{' '.join(f'{a}:{b}' for a,b in m[1:])}\t{'firm' if m[0][1]>1 else 'proposed'}\t{note}\n")
out=[]
for l in L:
    if l[:1]=='#':continue
    out.append(l if l[:1]=='@' else P.sub(lambda m:'{'+''.join(key.get(x.rstrip('?'),'?') for x in m[1].split())+'}',l))
open(T+'/decryption/letter.txt','w',encoding='utf-8').write('# Output of key.tsv, line by line as in transcription/letter.txt; clear words outside the braces.\n'+'\n'.join(out))
print(len(key),'numbers')
