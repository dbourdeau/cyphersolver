"""settle_g55.py: G pages (0046R 0047L 0050R 0051L 0051R 0052R 0063R 0064L 0080R) under RULE_C55.md.
Reader 1 = the package's counted file (readers A and B, settled blind on 18-20 Dec 2026: <page>_final.tsv, else _settled.tsv);
reader 2 = H (blind, numbers only, stamped 21 Dec 2026 23:42:00 GMT). Where they agree, reader 1 stands; where they differ, both options {a|b}.
The stopped lead's verdicts (settledG/) are not used. Writes settledG55/<page>.tsv and settledG55/PLACES.tsv."""
import csv,re,os,sys,difflib
sys.path.insert(0,os.path.dirname(__file__)); from align import opts,nopt,norm
B='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/'
PK=B+'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions/'
HD=B+'kirchmann_new_2026-12-21/H/'
TOK=r'\{[^}]*\}|~?x?[\d?]+'
def union(a,h):
    out=[];seen=set()
    for t in (a,h):
        for o in opts(t):
            k=nopt(o)
            if k not in seen: seen.add(k); out.append(o)
    return out[0] if len(out)==1 else '{'+'|'.join(out)+'}'
os.makedirs('settledG55',exist_ok=True); P=[]
NOTE={'0046R':'131 heading (added as run 0); 26, 1716, 22 dates','0047L':'order marks above two numbers','0050R':'252 on line 2: kept as {252|words} in run 0 (see its note)','0051L':'date 15.','0052R':'131 heading (added as run 0); dates','0063R':'paragraph mark 3)','0080R':'date'}
HEAD131={'0046R':'Copie de la lettre de','0052R':'Copie de la lettre d'}
for p in '0046R 0047L 0050R 0051L 0051R 0052R 0063R 0064L 0080R'.split():
    f=PK+p+'_final.tsv'; f=f if os.path.exists(f) else PK+p+'_settled.tsv'
    R=list(csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE))
    a=[]
    for ri,r in enumerate(R):
        for i,w in enumerate(re.findall(TOK,r['numbers'])): a.append(dict(r=ri,i=i,w=w,n=norm(w)))
    h=[]
    for r in csv.DictReader(open(HD+p+'.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
        t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^|=','',r['text'])
        for w in re.findall(TOK,t): h.append(dict(line=r['line'],w=w,n=norm(w)))
    new={}
    s=difflib.SequenceMatcher(None,[x['n'] for x in a],[x['n'] for x in h],autojunk=False)
    for op,i1,i2,j1,j2 in s.get_opcodes():
        if op=='equal': continue
        if op=='insert': P.append((p,'-','-','',' '.join(x['w'] for x in h[j1:j2]),'H only: '+NOTE.get(p,''))); continue
        if op=='delete' or (i2-i1)!=(j2-j1):
            for k in range(i1,i2): P.append((p,R[a[k]['r']]['run_no'],a[k]['i'],a[k]['w'],' '.join(x['w'] for x in h[j1:j2]) if k==i1 else '','unequal stretch: reader 1 kept'))
            continue
        for k in range(i1,i2):
            v=union(a[k]['w'],h[j1+k-i1]['w']); new[(a[k]['r'],a[k]['i'])]=v
            P.append((p,R[a[k]['r']]['run_no'],a[k]['i'],a[k]['w'],h[j1+k-i1]['w'],v))
    out=['run_no\tframe\tpage\tanchor_words\tnumbers\tnotes']
    if p=='0050R': out.append('0\t0050\tR\tdifferent entre\t{252|~xx}\tline 2: the words l\'Esp. (readers A, B) or 252, Goertz (readers H, K); not decided on the frame (22 Dec 2026). ~xx stands for the reading as words')
    if p in HEAD131: out.append(f'0\t{p[:4]}\t{p[4]}\t{HEAD131[p]}\t131\theading: 131 (Kirchmann) read by H; left out of the earlier files')
    for ri,r in enumerate(R):
        n=-1
        def sub(m):
            global n
            n+=1; return new.get((ri,n),m[0])
        out.append('\t'.join([r['run_no'],r['frame'],r['page'],r['anchor_words'],re.sub(TOK,sub,r['numbers']),'']))
    open(f'settledG55/{p}.tsv','w').write('\n'.join(out)+'\n')
with open('settledG55/PLACES.tsv','w') as g:
    g.write('page\trun\tplace\treader_1\treader_H\tsettled\n'); [g.write('\t'.join(map(str,x))+'\n') for x in P]
from collections import Counter
print(Counter(x[0] for x in P)); print(sum(1 for x in P if 'unequal' in x[5]), 'unequal;', sum(1 for x in P if 'H only' in x[5]),'H-only')
