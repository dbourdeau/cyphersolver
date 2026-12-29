import json,random,torch,time,sys
from transformers import AutoTokenizer,AutoModelForMaskedLM
torch.set_num_threads(10);random.seed(0);torch.manual_seed(0)
N='camembert-base';tk=AutoTokenizer.from_pretrained(N);M=AutoModelForMaskedLM.from_pretrained(N)
D=json.load(open('ads2.json',encoding='utf-8'))
import collections
c=collections.Counter(a for _,a,_ in D)
# authors kept out of training: used for the honesty test
held=[a for a,n in c.most_common() if a and 25<=n<=90][::3];json.dump(held,open('held.json','w'));print('held out',held)
T=[b for _,a,b in D if a not in held]
E=[tk(b,truncation=True,max_length=110)['input_ids'] for b in T];opt=torch.optim.AdamW(M.parameters(),lr=4e-5);M.train();t0=time.time();st=0
for ep in range(3):
    random.shuffle(E);E2=sorted(range(len(E)),key=lambda i:len(E[i])//12);B=[E2[i:i+16] for i in range(0,len(E2),16)];random.shuffle(B);L=0
    for b in B:
        n=max(len(E[i]) for i in b);x=torch.full((len(b),n),tk.pad_token_id);
        for r,i in enumerate(b):x[r,:len(E[i])]=torch.tensor(E[i])
        att=(x!=tk.pad_token_id);y=x.clone();p=random.choice([.15,.3,.45]);m=(torch.rand(x.shape)<p)&att&(x!=tk.bos_token_id)&(x!=tk.eos_token_id)
        if not m.any():continue
        y[~m]=-100;x[m]=tk.mask_token_id
        l=M(input_ids=x,attention_mask=att,labels=y).loss;l.backward();torch.nn.utils.clip_grad_norm_(M.parameters(),1);opt.step();opt.zero_grad();L+=l.item();st+=1
        if st%50==0:print(ep,st,'%.3f'%(L/50),'%.0fs'%(time.time()-t0),flush=True);L=0
M.save_pretrained('ft');tk.save_pretrained('ft')
