"""proofs.py: every No. 10 telegram of mssEC 16, 22 and 19 against every print on disk; proofs, contradictions and copies counted anew.
A telegram counts once: two ledger entries are one telegram when they stand at the same printed place or share 45% of their words in order."""
import sys,csv,pickle,collections,difflib,bisect; sys.path[:0]=['output/cipher_no10_2026-12-22','output/cipher_no10_2026-12-22/round2']
from big import *
from ledger import telegrams,book
import align
from verify_table import segs
from decode_final import tokens
from noprint_lib import eng
from final_table import MEAN,RX,MATE,base,HOMO,PRINTED,PLAIN
O='output/cipher_no10_2026-12-22/'
NINE={'22-6105-1','16-8418-2','16-8438-2','16-8439-1','16-8237-2'}
TT={t['id']:t for n in('mssEC16','mssEC22','mssEC19') for t in telegrams(n)}
IDS=[i for i,t in TT.items() if i not in NINE and book(t['text'])=='10' and len(align.norm(t['text']))>=8]+[]
def dec(i):
    y=[]
    for x,b,k,v in tokens(TT[i]['text'])[1]:
        if k!='blind': y+=eng(v,x) if k=='code' else [x]
    return y
if __name__=='__main__':
    print(len(IDS),collections.Counter(i[:2] for i in IDS))
    Q={('r',i):align.norm(TT[i]['text']) for i in IDS}; Q.update({('d',i):dec(i) for i in IDS})
    B=best(Q,.2); pickle.dump({k:v[:8] for k,v in B.items()},open(R2+'proofs.pkl','wb'))
