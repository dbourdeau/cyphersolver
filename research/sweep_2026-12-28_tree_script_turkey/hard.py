import det2,pickle,random,glob,os,numpy as np,sys,cv2
from concurrent.futures import ProcessPoolExecutor
def neg(f):
    M=pickle.load(open('clf.pkl','rb'));im=det2.load(f)
    if im is None:return []
    o=[]
    for R in det2.comps(im):
        if not R or len(R)>4000:continue
        X=[det2.feat(m) for _,m in R];p=M.decision_function(np.array(X))
        o+=[x for x,v in zip(X,p) if v>-2.5]+random.sample(X,min(len(X),25))
    return o
if __name__=='__main__':
    known={'p93':set(range(8,67)),'mcg':{277}}
    F=[f for f in glob.glob('scan/hits/*.jpg') if 'PERS.93' not in f]
    for d in ('p93','mcg','a52','p44a','p110','g60','g1178','g330','g406','g147','g105','p85'):
        for f in glob.glob(f'tuh/{d}/*.jpg'):
            b=os.path.basename(f)[:4]
            if b.isdigit() and int(b) not in known.get(d,()):F.append(f)
    random.seed(3);random.shuffle(F);F=F[:1100]
    with ProcessPoolExecutor(6) as e:N=[x for r in e.map(neg,F,chunksize=8) for x in r]
    random.seed(7);X=[det2.feat(det2.tree()) for _ in range(20000)]
    print(len(F),len(N),len(X))
    from sklearn.ensemble import HistGradientBoostingClassifier
    M=HistGradientBoostingClassifier(max_iter=500,learning_rate=.08,max_leaf_nodes=48).fit(np.array(X+N,dtype=np.float32),[1]*len(X)+[0]*len(N))
    pickle.dump(M,open('clf2.pkl','wb'));print('ok')
