import pickle,re,unicodedata,numpy as np
A='αβγδεζηθικλμνξοπρστυφχψω';I={c:i for i,c in enumerate(A)}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()).replace('ς','σ').replace('ϲ','σ')
    return ''.join(c for c in s if c in I)
if __name__=='__main__':
    d=pickle.load(open('../../../docs.pkl','rb'))
    buf=[];n=0
    for k,v in d:
        t=norm(v)
        if len(t)>60 and len(t)/max(1,len(re.sub(r'\s','',v)))>.6: buf.append(t);n+=len(t)
        if n>12_000_000:break
    x=np.array([I[c] for c in ''.join(buf)],dtype=np.int64);print(len(x))
    c1=np.bincount(x,minlength=24)+1.
    c2=np.bincount(x[:-1]*24+x[1:],minlength=576).reshape(24,24)
    c3=np.bincount(x[:-2]*576+x[1:-1]*24+x[2:],minlength=13824).reshape(24,24,24)
    c4=np.bincount(x[:-3]*13824+x[1:-2]*576+x[2:-1]*24+x[3:],minlength=24**4).reshape((24,)*4)
    p1=c1/c1.sum();p2=(c2+20*p1)/(c2.sum(1,keepdims=True)+20)
    p3=(c3+20*p2[None])/(c3.sum(2,keepdims=True)+20)
    p4=(c4+20*p3[None])/(c4.sum(3,keepdims=True)+20)
    np.savez('gk.npz',p1=p1,l4=np.log2(p4).astype('f4'));np.save('gkx.npy',x[:3_000_000].astype('i1'))
