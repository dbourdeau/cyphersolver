import csv,re,sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key_v1 import KEY,CODES
def load(p):
    runs=[]
    for r in csv.DictReader(open(p),delimiter='\t'):
        toks=re.findall(r'\{[^}]*\}|\S+',r['numbers'])
        out=[]
        for t in toks:
            if t.startswith('{'): out.append(('DOUBT',t)); continue
            t=re.sub(r'\?.*','',t)
            out.append(('N',int(t)) if t.isdigit() else ('X',t))
        runs.append((r['run_no'],r['anchor_words'],out))
    return runs
def dec(runs,key):
    """Return per run the decoded string (codes and doubtful groups break runs into segments for scoring)."""
    res=[]
    for rn,anc,toks in runs:
        text='';segs=[];cur=''
        for k,v in toks:
            if k=='N' and v in key: text+=key[v]; cur+=key[v]
            else:
                lab=CODES.get(v,'[%s]'%v) if k=='N' else '[?]'
                text+=lab; 
                if cur: segs.append(cur); cur=''
        if cur: segs.append(cur)
        res.append((rn,anc,text,segs))
    return res
if __name__=='__main__':
    for rn,anc,text,segs in dec(load(sys.argv[1]),KEY): print(rn,'|',anc[-40:],'|',text)
