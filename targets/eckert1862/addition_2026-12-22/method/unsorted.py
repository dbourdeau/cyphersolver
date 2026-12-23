"""unsorted.py: telegrams of mssEC 16 and 22 that ledger.book() left as none/mixed. Those in print: how many words agree with the No. 10 table. Those not in print: listed with their printed-list words."""
from recount import *
from ledger import book
from final_table import PLAIN
import glob
if __name__=='__main__':
    C=[i for i,t in TT.items() if i[:2]!='19' and i not in IDS and i not in NINE and book(t['text'])!='9']
    BB=best({('r',i):align.norm(TT[i]['text']) for i in C}|{('d',i):dec(i) for i in C},.3); pickle.dump({k:v[:6] for k,v in BB.items()},open(R2+'unsorted.pkl','wb'))
    n9=0
    for i in C:
        w=align.norm(TT[i]['text']); X=[x for x in BB.get(('r',i),[]) if x[0]>=.35][:4]; cw=[x for x in w if base(x) or x in PRINTED]
        if X:
            S=[segs(w,x[3]) for x in X]; ok=[];no=[];un=[]
            for p,x in enumerate(w):
                b=base(x)
                if not b: continue
                g=[s[p] for s in S if s[p]]
                if not g or any(y[0]=='same' for y in g): continue
                if b not in MEAN: un.append((x,g[0][1][:40])); continue
                (ok if any(RX[b].search(y[1]) for y in g) else no).append((x,g[0][0],g[0][1][:40]))
            if ok or no or un: print('PRINT',i,TT[i]['pages'][0],book(TT[i]['text']),X[0][0],vol(X[0][1]),page(X[0][1],X[0][2]+70),'| OK',[o[0] for o in ok],'| NO',no,'| OTHER',un)
        elif cw and len(w)>=6: print('NOPRINT',i,TT[i]['pages'][0],book(TT[i]['text']),[x[0] for x in BB.get(('r',i),[(0,)])[:1]],[x[0] for x in BB.get(('d',i),[(0,)])[:1]],cw,'|',' '.join(TT[i]['text'].split())[:260])
