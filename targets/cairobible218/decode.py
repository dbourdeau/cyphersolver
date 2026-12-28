"""Decode transcription.txt with key.tsv. Prints the letters as written and with the four slips put right."""
import os,sys
sys.stdout.reconfigure(encoding='utf8')
d=os.path.dirname(os.path.abspath(__file__))
K={int(a):(b,c) for a,b,c in (l.rstrip('\n').split('\t') for l in open(d+'/key.tsv',encoding='utf8') if l[0].isdigit())}
L=[[int(x) for x in l.split()] for l in open(d+'/transcription.txt',encoding='utf8') if l[0].isdigit()]
nums=sorted(K);up=lambda n:nums[nums.index(n)+1]
SLIP={(1,9),(1,10),(2,3),(2,5)}   # (line, place) counted from 0: written one step too low
print('as written');[print('  ',' '.join(K[n][1] for n in l)) for l in L]
print('slips put right');[print('  ',' '.join(K[up(n) if (i,j) in SLIP else n][1] for j,n in enumerate(l))) for i,l in enumerate(L)]
t=sum(map(len,L));print(f'{t-len(SLIP)} of {t} numbers exact')
