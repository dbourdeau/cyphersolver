"""usage: compare_no3.py words_no3.tsv no3_reading.md clear.tsv : the reading of No 3, written before the clear copy was seen, against that copy.
1. each cipher word (dictionary form of the table) looked up in order in the clear, first four letters, spelling normalised;
2. word differences between the whole reading and the clear, spelling normalised."""
import re,sys
from difflib import SequenceMatcher
def n(s):
    s=s.lower()
    for a,b in (('ä','a'),('ö','o'),('ü','u'),('ae','a'),('oe','o'),('ß','s'),('y','i'),('j','i'),('ck','k'),('tz','z'),('th','t'),('c','k'),('dt','t'),('ie','i'),('v','f')): s=s.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',re.sub('[^a-z]','',s))
cl=open(sys.argv[3],encoding='utf8').read().split('P: S:')[0]
cl=' '.join(l.split('\t',1)[1] for l in cl.splitlines() if l and l[0]!='#' and '\t' in l).replace('[?]','')
cl=re.sub(r'(\w)-\s+(\w)',r'\1\2',cl); C=re.findall(r'[A-Za-zÄÖÜäöüß]+',cl); N=[n(x) for x in C]
W=[l.split('\t')[1] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:] if l[0]!='#']
p=0;miss=[]
for w in W:
    for part in w.split():
        a=n(part)[:4]; j=next((j for j in range(p,min(p+30,len(N))) if N[j].startswith(a[:min(4,len(a))])),None)
        if j is None: miss.append(part+' ('+w+')')
        else: p=j+1
print(len(W),'cipher words; parts not found in order in the clear:',miss)
r=re.sub(r'<!--.*?-->','',open(sys.argv[2],encoding='utf8').read(),flags=re.S); r='\n'.join(r.splitlines()[1:])
R=re.findall(r'[A-Za-zÄÖÜäöüß]+',r.replace('*',''))
sm=SequenceMatcher(None,[n(x) for x in R],N,autojunk=False)
print('reading',len(R),'words, clear',len(C),'words, equal',sum(b.size for b in sm.get_matching_blocks()))
for t,i,j,k,l in sm.get_opcodes():
    if t!='equal': print(' reading:',' '.join(R[i:j]) or '-','| clear:',' '.join(C[k:l]) or '-')
