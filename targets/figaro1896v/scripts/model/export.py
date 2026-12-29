from joint import *
class W(torch.nn.Module):
    def __init__(s):
        super().__init__();s.r=M.roberta;s.d=H_.dense;s.n=H_.layer_norm
        s.W=torch.nn.Parameter(H_.decoder.weight[CID].T.clone());b=H_.decoder.bias if H_.decoder.bias is not None else H_.bias;s.b=torch.nn.Parameter(b[CID].clone())
    def forward(s,x,m,p):
        h=s.r(input_ids=x,attention_mask=m).last_hidden_state
        h=h[torch.arange(h.shape[0]),p];h=s.n(torch.nn.functional.gelu(s.d(h)));return torch.log_softmax(h@s.W+s.b,-1)
w=W().eval();x=torch.randint(10,3000,(4,17));m=torch.ones_like(x);p=torch.tensor([1,2,3,4])
torch.onnx.export(w,(x,m,p),'m.onnx',input_names=['x','m','p'],output_names=['o'],dynamic_axes={'x':{0:'b',1:'n'},'m':{0:'b',1:'n'},'p':{0:'b'},'o':{0:'b'}},opset_version=17,dynamo=False)
print('exported')
import onnxruntime as ort
print(ort.get_available_providers())
s=ort.InferenceSession('m.onnx',providers=['DmlExecutionProvider','CPUExecutionProvider']);print(s.get_providers())
S=[[w for w in b.split()][:20] for _,a,b in D if a=='Y7'][:40];Q=[enc2(z,3) for z in S if len(z)>4]*4;ref=fast(Q[:40])
def g(seqs,bs=64):
    out=[]
    for a in range(0,len(seqs),bs):
        b=seqs[a:a+bs];x=torch.full((bs,64),tk.pad_token_id);p=torch.zeros(bs,dtype=torch.long)
        for r,(q,k) in enumerate(b):x[r,:len(q)]=torch.tensor(q);p[r]=k
        x[len(b):,:3]=5
        o=s.run(None,{'x':x.numpy(),'m':(x!=tk.pad_token_id).long().numpy(),'p':p.numpy()})[0];out+=list(torch.tensor(o)[:len(b)])
    return out
g(Q)
t=time.time();c=g(Q);print(len(Q),'gpu',time.time()-t,'max diff',max(float((a-b).abs().max()) for a,b in zip(ref,c)))
