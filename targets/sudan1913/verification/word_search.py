"""Rank segmentations that can be produced by one unknown reciprocal substitution.

The fixed word counts are from an existing independent English corpus in the DB
repository. A beam search is appropriate for this short diagnostic, not a proof
that the highest candidate is the message.
"""
from pathlib import Path
from collections import defaultdict
import itertools,json,math,random,string,sys
from key_test import pairs,fit_reciprocal
out=Path(__file__).resolve().parent
counts=out.parent/'flemming1716_package_2026-12-06/wt-flemming1716/targets/cobham1588/wordfreq.tsv'
class Node:
    def __init__(self):
        self.edges={}
        self.mass=0
        self.count=0
root=Node()
for line in counts.read_text().splitlines():
    word,s=line.split('\t')
    if not word.isascii() or not word.isalpha() or (len(word)==1 and word not in ('a','i')): continue
    n=root
    for ch in word:
        n.mass+=int(s);n=n.edges.setdefault(ch,Node())
    n.count=int(s);n.mass+=int(s)
N=root.mass
# Byte value 255 means the key entry remains unknown.
def extend(key,c,p):
    cc=ord(c)-97;pp=ord(p)-97
    if cc==pp or key[cc] not in (255,pp) or key[pp] not in (255,cc):return None
    if key[cc]!=255:return key
    new=bytearray(key);new[cc]=pp;new[pp]=cc
    return bytes(new)
def ranked(cipher,width):
    states=[(0.0,0.0,bytes([255])*26,root,'')]
    finals={}
    for idx,c in enumerate(cipher):
        candidates=[]
        last=idx+1==len(cipher)
        for _,complete,key,node,text in states:
            for p,child in node.edges.items():
                trial=extend(key,c,p)
                if trial is None:continue
                phrase=text+p
                if child.count:
                    cost=complete+math.log(child.count/N)
                    if last:finals[phrase]=cost
                    else:candidates.append((cost,cost,trial,root,phrase+' '))
                if child.edges and not last:
                    partial=complete+math.log(child.mass/N)
                    candidates.append((partial,complete,trial,child,phrase))
        candidates.sort(key=lambda x:-x[0])
        states=candidates[:width]
    return sorted(finals.items(),key=lambda x:-x[1])[:15]
if __name__=='__main__':
    width=int(sys.argv[1]) if len(sys.argv)>1 else 2500
    c,p=pairs[2];key=fit_reciprocal(c[1:],p[1:]);key.update({'h':'y','y':'h'})
    texts={'target':'wftzkccuqkknpbyxpoytxuota','target alternate g':'wftzkccugkknpbyxpoytxuota',
           'target alternate u':'wftzkccuqkkupbyxpoytxuota','target alternate g u':'wftzkccugkkupbyxpoytxuota'}
    for phrase in ['continuationofexamination','perhapsnotnecessaryrefer','underwilsoninplaceofsagar']:
        texts['control '+phrase]=''.join(key[a] for a in phrase)
    results={label:ranked(s,width) for label,s in texts.items()}
    (out/f'beam-{width}.json').write_text(json.dumps(results,indent=2)+'\n')
    for k,rows in results.items():print(k,rows[:3])
