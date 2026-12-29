import json,torch,math,collections,random
from transformers import AutoTokenizer,AutoModelForMaskedLM
torch.set_num_threads(int(__import__("os").environ.get("TH","5")))
tk=AutoTokenizer.from_pretrained('ft');M=AutoModelForMaskedLM.from_pretrained('ft').eval();MASK=tk.mask_token_id
D=json.load(open('ads2.json',encoding='utf-8'))
wc=collections.Counter(w for *_,b in D for w in b.replace("'","' ").replace('.',' ').replace(',',' ').split())
# candidate words: single-piece words
CAND=[];CID=[]
for w,n in wc.items():
    i=tk.convert_tokens_to_ids('▁'+w)
    if i!=tk.unk_token_id and (len(w)>1 or w in('à','a','y')) and w.isalpha():CAND.append(w);CID.append(i)
extra='lettre dépêche photo fleurs violettes réponse voyage soir matin demain hier toujours absence départ retour bonheur désir espoir lèvres yeux seins bouche cou mains corps cheveux front joues âme vie coeur amour'.split()
for w in extra:
    i=tk.convert_tokens_to_ids('▁'+w)
    if i!=tk.unk_token_id and w not in CAND:CAND.append(w);CID.append(i)
CID=torch.tensor(CID);IX={w:i for i,w in enumerate(CAND)}
@torch.no_grad()
def slots(seqs):
    """seqs: list of token-id lists (with masks) and the position asked -> log-probs over CAND"""
    out=[]
    for a in range(0,len(seqs),32):
        b=seqs[a:a+32];n=max(len(s) for s,_ in b);x=torch.full((len(b),n),tk.pad_token_id)
        for r,(s,_) in enumerate(b):x[r,:len(s)]=torch.tensor(s)
        lg=M(input_ids=x,attention_mask=(x!=tk.pad_token_id)).logits
        for r,(_,p) in enumerate(b):out.append(torch.log_softmax(lg[r,p],-1)[CID])
    return torch.stack(out)
def enc(words,q):
    """words: list of str or None (=unknown); q index asked"""
    s=[tk.bos_token_id];p=None
    for i,w in enumerate(words):
        if i==q or w is None:
            if i==q:p=len(s)
            s.append(MASK)
        else:s+=tk(w,add_special_tokens=False)['input_ids']
    return s+[tk.eos_token_id],p
def combine(L,P0,lam):  # sum over contexts with the prior counted once
    n=L.shape[0];return L.sum(0)-lam*(n-1)*P0
