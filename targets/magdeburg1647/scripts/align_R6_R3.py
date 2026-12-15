import sys,difflib,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dec_SP2 import words
def r3words(p):
    out=[];carry=''
    for line in open(p,encoding='utf-8'):
        if line.startswith('#'): continue
        toks=[t for t in line.replace('|',' ').split()]
        for t in toks:
            t=t.strip('?:.,()')
            if t: out.append(t)
    return out
a=words(sys.argv[1]); b=r3words(sys.argv[2])
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
same=sum(bl.size for bl in sm.get_matching_blocks())
print('R6 words',len(a),'R3 tokens',len(b),'identical aligned',same)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(op,' '.join(a[i1:i2]),'|',' '.join(b[j1:j2]))
