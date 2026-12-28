"""Decode tree counts (right strokes = abjad word, left = place, both from 1). Input: counts_06hk3655.tsv"""
import sys
W=['ابجد','هوز','حطي','كلمن','سعفص','قرشت','ثخذ','ضظغ']
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if l.strip() and l[0]!='#']
trees=0;bad=0
for r in rows:
    s=''
    for p in r[1].split():
        if p=='?':s+='?';continue
        a,b=map(int,p.split('-'));trees+=1
        try:s+=W[a-1][b-1]
        except IndexError:s+='!';bad+=1
    print('\t'.join([r[0],r[1],s]+r[2:]))
print(f'# {len(rows)} groups, {trees} trees, {bad} impossible pairs')
