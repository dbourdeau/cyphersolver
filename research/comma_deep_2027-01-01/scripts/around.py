"""Print the lines around given rows of twins.tsv.  around.py data_dir twins.tsv out.txt "shelfmark part:line" ..."""
import sys,glob,gzip,json,collections
d,tf,of=sys.argv[1:4];W=collections.defaultdict(list)
T=[l.rstrip('\n').split('\t') for l in open(tf,encoding='utf8')]
for q in sys.argv[4:]:
    s,n=q.rsplit(':',1)
    for r in T:
        if r[3]==n and r[1].endswith(s):W[r[2]].append((int(n),r[1]))
print(len(W),'books',flush=True);o=open(of,'w',encoding='utf8')
for f in sorted(glob.glob(d+'/*.jsonl.gz')):
    for s in gzip.open(f,'rt',encoding='utf8'):
        k=s.find('"man"');h=s[k:k+200]
        m=next((m for m in W if m in h),None)
        if not m:continue
        j=json.loads(s);L=[(p['p'],l) for p in j['pages'] for l in p['l']]
        for n,sh in W[m]:
            o.write(f'##### {sh} {m} line {n} page {L[n][0]} xywh {L[n][1][2:6]}\n')
            for i in range(max(0,n-7),min(len(L),n+8)):o.write(('>> ' if i==n else '   ')+L[i][1][6]+'\n')
            o.flush()
