import sys,os,pickle,math
S=sys.argv[1]; os.environ['LAM']='0.3'
src=open(S+'/refine3.py',encoding='utf8').read().split('_s,_bm,_b=')[0]
sys.argv=[sys.argv[0],S,'x','x','0']; os.environ['TRANS']='trans3.txt'
exec(src)
s0,bm0,_=pickle.load(open(S+'/best6.pkl','rb'))
base=np.array([letters.index({s:letters[bm0[i]] for i,s in enumerate(s0)}[s]) for s in signs])
def mod(ch):
    m2=base.copy()
    for k,v in ch.items(): m2[signs.index(k)]=letters.index(v)
    return sc(m2)
print('base',round(sc(base),1))
for ch in [{'h':'c'},{'C':'d'},{'h':'c','C':'d'}]: print(ch,round(mod(ch),1))
