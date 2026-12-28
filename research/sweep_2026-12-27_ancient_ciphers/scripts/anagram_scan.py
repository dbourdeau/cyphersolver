# usage: python -X utf8 -I anagram_scan.py iphi.json   (iphi.json = Greek set of the Ithaca / Aeneas release)
# formula words of Greek inscriptions written as anagrams: windows of the same length with the same letters, not the word itself
import json,re,sys
from collections import Counter,defaultdict
sys.stdout.reconfigure(encoding='utf8')
W='προσκυνημα προσκυνησας κυριε βοηθησον βοηθει μνημης χαριν χαιρετε καταχθονιοις ζησας ετων θεοις μνησθη εμνησθη ανεθηκεν ευξαμενος υγιεια γυναικος αγαθη τυχη ιστορησας μνημειον εποιησεν ευτυχως'.split()
W=[w for w in W if len(w)>=8]
J=json.load(open(sys.argv[1],encoding='utf8'))
D=defaultdict(list)
for w in W: D[len(w)].append((w,''.join(sorted(w))))
C=Counter()
for j in J:
    t=re.sub(r'[\[\]]','',j['text'].replace('ς','σ')); 
    if len(t)>400: continue
    for run in re.sub(r'[^α-ω\-0]','',t).replace('0','-').split('-'):
        for n,l in D.items():
            for a in range(len(run)-n+1):
                s=run[a:a+n]; k=''.join(sorted(s))
                for w,kk in l:
                    if k==kk and s!=w:
                        C[w]+=1; print(w,s,j['id'],(j.get('metadata') or '')[:70],'|',t[:140])
print(C)
