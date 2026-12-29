from mlm import *
import numpy as np
H_=M.lm_head
class W(torch.nn.Module):
    def __init__(s):super().__init__();s.r=M.roberta;s.d=H_.dense;s.n=H_.layer_norm
    def forward(s,x,m,p):
        h=s.r(input_ids=x,attention_mask=m).last_hidden_state;h=h[torch.arange(h.shape[0]),p];return s.n(torch.nn.functional.gelu(s.d(h)))
x=torch.randint(10,3000,(4,17))
torch.onnx.export(W().eval(),(x,torch.ones_like(x),torch.tensor([1,2,3,4])),'h.onnx',input_names=['x','m','p'],output_names=['o'],dynamic_axes={'x':{0:'b',1:'n'},'m':{0:'b',1:'n'},'p':{0:'b'},'o':{0:'b'}},opset_version=17,dynamo=False)
b=H_.decoder.bias if H_.decoder.bias is not None else H_.bias
torch.save((H_.decoder.weight.detach().clone(),b.detach().clone()),'head.pt');print('ok')
