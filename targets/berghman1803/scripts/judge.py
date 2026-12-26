"""judge.py ID N TIER READING NOTE : set the hand judgement of word N in reading/R_ID.tsv"""
import sys
id,n,tier,rd,note=sys.argv[1:6]; f=f'reading/R_{id}.tsv'
L=open(f).read().rstrip('\n').split('\n')
for i,l in enumerate(L):
    c=l.split('\t')
    if c[0]==n: c[3],c[4],c[5]=tier,rd,note; L[i]='\t'.join(c[:6])
open(f,'w').write('\n'.join(L)+'\n')
