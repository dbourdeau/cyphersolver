"""How often would chance give readings this good?  python control.py lm.pkl [n]
A) the fixed key of the glossed runs, best path on an unread run, against the same key with its value sets dealt out at random over the numbers."""
import sys,random,math
from lm import LM
import table
L=LM(sys.argv[1]); N=int(sys.argv[2]) if len(sys.argv)>2 else 2000; R=random.Random(1)
def best(toks,T,left,right,W=200):
    beam=[(0.,left[-5:],'')]
    for t in toks:
        new={}
        for s,h,x in beam:
            for v,c in T[t].items():
                q,h2=L.add(h,v); 
                if h2 not in new or new[h2][0]<s+q: new[h2]=(s+q,h2,x+v+' ')
        beam=sorted(new.values(),reverse=True)[:W]
    return max((s+L.add(h,right)[0],x) for s,h,x in beam)
G={k:v for k,v in table.T.items()}
G['35']={'ne':0}; G['24']={'o':0,'et':0,'en':0,'e':0}; G['16']={'l':0}; G['44']={'leroi':0,'roi':0}     # only what the glosses give
G['25']={'o':0}
tests={'occasions':('24 68 26 4 46 24 30 27'.split(),),'soulager':('p 52 29 51 1 17'.split(),)}
runs=[('P2 all but 25 and 16 (glossed values only)','68 26 25 4 16 46 24 30 27'.split(),'ueuquesubiectensachargeet','ilrefuteracestimpression'),
      ('end of the Portugal passage','19 31 29 68 27'.split(),'pourauoirpension','dontonluiauoitfaictouuerture'),
      ('soulager','27 26 35 1 p 52 35 29 51 1 17'.split(),'','')]
G['25']={x:0 for x in 'abcdefghilmnopqrstu'}; G['16']={x:0 for x in ['l']+[c+'a' for c in 'bcdfglmnprstu']+[c+'e' for c in 'bcdfglmnprstu']+[c+'i' for c in 'bcdfglmnprstu']+[c+'o' for c in 'bcdfglmnprstu']}
G['35']={**{x:0 for x in 'abcdefghilmnopqrstu'},'ne':0}
free={'25','16','35'}
if __name__=="__main__":
  for name,toks,l,r in runs:
      s0,x0=best(toks,G,l,r); fixed=[k for k in G if k not in free]; vals=[G[k] for k in fixed]; ge=0; top=[]
      for _ in range(N):
          R.shuffle(vals); K=dict(zip(fixed,vals)); K.update({k:G[k] for k in free}); s,x=best(toks,K,l,r); ge+=s>=s0; top.append((s,x))
      top.sort(reverse=True); print(name,'| ours',round(s0,1),x0,'| shuffled as good:',ge,'of',N,'| best shuffled',[(round(s,1),x) for s,x in top[:3]])
