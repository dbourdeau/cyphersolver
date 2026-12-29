# scoring on the graphics card. scores(list of (ids,pos)) -> tensor [n, candidates]
import os,json,collections,random,math,time,torch,numpy as np
import onnxruntime as ort
from transformers import AutoTokenizer
torch.set_num_threads(2)
DEV=int(os.environ.get('DEV','0'))
so=ort.SessionOptions();so.enable_mem_pattern=False;so.log_severity_level=3
S_=ort.InferenceSession('m.onnx',so,providers=[('DmlExecutionProvider',{'device_id':DEV})]) if os.path.exists('m.onnx') else None
tk=AutoTokenizer.from_pretrained('ft');MASK=tk.mask_token_id;PAD=tk.pad_token_id
if not os.path.exists('cand.json'):
    import mlm;json.dump(mlm.CAND,open('cand.json','w',encoding='utf-8'))
CAND=json.load(open('cand.json',encoding='utf-8'));IX={w:i for i,w in enumerate(CAND)}
D=json.load(open('ads2.json',encoding='utf-8'));P0=torch.load('P0.pt')
def scores(seqs):
    out=torch.empty(len(seqs),len(CAND));B=collections.defaultdict(list)
    for i,(s,_) in enumerate(seqs):B[next(b for b in(20,28,40,60,100) if len(s)<=b)].append(i)
    for n,ix in B.items():
        bs={20:128,28:96,40:64,60:32,100:16}[n]
        for a in range(0,len(ix),bs):
            c=ix[a:a+bs];k=len(c);z=next(q for q in(8,16,32,64,96,128) if q>=k)
            x=np.full((z,n),PAD,dtype=np.int64);p=np.zeros(z,dtype=np.int64);x[k:,:3]=5
            for r,i in enumerate(c):s,q=seqs[i];x[r,:len(s)]=s;p[r]=q
            o=S_.run(None,{'x':x,'m':(x!=PAD).astype(np.int64),'p':p})[0];out[c]=torch.from_numpy(o[:k])
    return out
_c={}
def tok(w):
    if w not in _c:_c[w]=tk(w,add_special_tokens=False)['input_ids']
    return _c[w]
def enc(words,q,win=24):
    a=max(0,q-win);words=words[a:q+win];q-=a;s=[tk.bos_token_id];p=None
    for i,w in enumerate(words):
        if i==q:p=len(s)
        if i==q or w is None:s.append(MASK)
        else:s+=tok(w)
    return s+[tk.eos_token_id],p
if __name__=='__main__':
    S=[b.split()[:22] for _,a,b in D[:900] if len(b.split())>5];Q=[enc(s,3) for s in S][:512];scores(Q)
    t=time.time();scores(Q);print('DEV',DEV,'%.0f per second'%(512/(time.time()-t)))
