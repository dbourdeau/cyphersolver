"""Compare disjoint sign windows with one internal gap and one mismatch."""

import csv
from collections import defaultdict
from last_line import transcription

def search(sections, width):
    exact = defaultdict(list)
    for section, rows in sections.items():
        for start in range(len(rows)-width+1):
            refs, signs = zip(*rows[start:start+width])
            if '?' in signs:
                continue
            for j in range(width):
                exact[j,signs[:j]+signs[j+1:]].append((section,start,refs[0],signs[j]))
    for section,rows in sections.items():
        for start in range(len(rows)-width):
            refs, signs = zip(*rows[start:start+width+1])
            if '?' in signs:
                continue
            for gap in range(1,width):
                reduced=signs[:gap]+signs[gap+1:]
                for j in range(width):
                    for other,i,ref,variant in exact[j,reduced[:j]+reduced[j+1:]]:
                        if other==section and i<start+width+1 and start<i+width:
                            continue
                        if variant!=reduced[j]:
                            yield ref,refs[0],refs[gap],signs[gap],variant,reduced[j]

s=defaultdict(list)
for f,l,p,_,_,k,*_ in transcription():
    s[f,f=='v' and int(l)>=12].append((p,k))
with open('../medici1521/decryption-tokens.tsv') as f:
    control=[(r['line']+'.'+r['position'],r['sign']) for r in csv.DictReader(f,delimiter='\t')]
for n in range(7,10):
    for name, sections in [('733',s),('734',{0:control})]:
        found=list(search(sections,n))
        print(name,n,len(found),found)
