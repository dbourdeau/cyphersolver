import sys,pickle,os
os.environ['LAM']='0.3'; os.environ['TRANS']='trans4.txt'
src=open('refine3.py',encoding='utf8').read().split('_s,_bm,_b=')[0]
sys.argv=['x','.','x','x','0']; exec(src)
s0,bm,_=pickle.load(open('nr5.pkl','rb'))
def tot(drop):
    t=0
    for ch in chunks:
        s=''.join(''.join(letters[bm[signs.index(c)]] for c in w if c!=drop) for w in ch)
        if s: t+=seg(s)+0.4*m.score_idx(np.array([letters.index(c) for c in s]))
    return t
base=tot(None); n={c:text.count(c) for c in signs}
res=sorted(((tot(c)-base)/n[c],c,n[c]) for c in signs)[::-1]
# a letter costs about this much when removed at random; compare signs with each other
for g,c,k in res[:7]: print(c,'count',k,'gain per deletion',round(g,2),'value',letters[bm[signs.index(c)]])
