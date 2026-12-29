import os
os.environ["OMP_NUM_THREADS"]="1"
import cv2,numpy as np,sys,glob,os,random,pickle
S=32
cv2.setNumThreads(1)
from skimage.feature import hog
def feat(m):
    h,w=m.shape;k=28/max(h,w);r=cv2.resize(m.astype(np.float32),(max(1,int(w*k)),max(1,int(h*k))),interpolation=cv2.INTER_AREA)
    c=np.zeros((S,S),np.float32);y=(S-r.shape[0])//2;x=(S-r.shape[1])//2;c[y:y+r.shape[0],x:x+r.shape[1]]=r
    c8=(np.clip(c,0,1)*255).astype(np.uint8)
    return np.concatenate([hog(c8,orientations=9,pixels_per_cell=(8,8),cells_per_block=(2,2)),cv2.resize(c,(16,16),interpolation=cv2.INTER_AREA).ravel(),[w/h,m.mean()]]).astype(np.float32)
def tree():
    H=random.randint(16,60);sc=4;h=H*sc;W=h*3;im=np.zeros((h*2,W),np.uint8);cx=W/2
    th=max(1,int(h*random.uniform(.05,.12)));lean=random.uniform(-.35,.35)
    top=h*.3;bot=h*1.3;f=lambda t:(cx+lean*(1-t)*h+random.uniform(-1,1)*h*.01,top+t*(bot-top))
    cv2.line(im,tuple(map(int,f(0))),tuple(map(int,f(1))),255,th)
    while 1:
        r,l=random.randint(0,8),random.randint(0,7)
        if max(r,l)>=3 or (r>=2 and l>=2) or (r+l>=3 and min(r,l)>=1): break
    ang=random.uniform(.15,1.1);L=random.uniform(.3,.6);down=random.random()<.06
    span=random.uniform(.45,.9);t0=random.uniform(0,.12)
    for n,s in ((r,1),(l,-1)):
        a=ang+random.uniform(-.2,.2)
        for i in range(n):
            t=t0+span*(i+.0)/max(n,1)*random.uniform(.92,1.08) if n>1 else t0+random.uniform(.05,.4)
            p=f(min(t+.08,.97));q=(p[0]+s*L*h*np.cos(a)*random.uniform(.8,1.2),p[1]-(-1 if down else 1)*L*h*np.sin(a)*random.uniform(.8,1.2))
            cv2.line(im,tuple(map(int,p)),tuple(map(int,q)),255,max(1,int(th*random.uniform(.7,1.1))))
    im=cv2.resize(im,None,fx=1/sc,fy=1/sc,interpolation=cv2.INTER_AREA)
    im=cv2.GaussianBlur(im,(3,3),random.uniform(.3,1));m=(im>random.randint(70,140)).astype(np.uint8)
    n,lb,s,c=cv2.connectedComponentsWithStats(m,connectivity=8)
    if n<2:return tree()
    i=1+np.argmax(s[1:,4]);x,y,w,hh,a=s[i]
    if w<6 or hh<8:return tree()
    return (lb[y:y+hh,x:x+w]==i).astype(np.uint8)
def load(f,W=1200):
    im=cv2.imdecode(np.fromfile(f,np.uint8),1)
    if im is None:return None
    s=W/im.shape[1];return cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def keep(m):
    c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    if not c: return False
    big=max(range(len(c)),key=lambda i:len(c[i]) if h[0][i][3]<0 else 0)
    if sum(1 for i in range(len(c)) if h[0][i][3]>=0 and cv2.contourArea(c[i])>6)>1: return False
    hull=cv2.contourArea(cv2.convexHull(c[big]));return hull>0 and m.sum()/hull<.90
def comps(im,one=0):
    H,W=im.shape[:2];out=[]
    for ch in ((im.min(axis=2),) if one else (im.min(axis=2),im[:,:,2])):
        t=cv2.adaptiveThreshold(cv2.GaussianBlur(ch,(3,3),0),255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,41,14)//255
        n,l,s,c=cv2.connectedComponentsWithStats(t,connectivity=8);R=[]
        for i in range(1,n):
            x,y,w,h,a=s[i]
            if h<13 or h>95 or w<8 or w>95 or not .5<h/w<4 or a>.62*w*h: continue
            R.append(((x,y,w,h),(l[y:y+h,x:x+w]==i).astype(np.uint8)))
        out.append(R)
    return out
M=None
def page1(im,W0,gap=2.5):
    H,W=im.shape[:2];best=(0,0,'')
    for R in comps(im,1):
        R=[r for r in R if keep(r[1])]
        if not R or len(R)>4000: continue
        p=M.decision_function(np.array([feat(m) for _,m in R]))
        P=sorted([(b,v) for (b,_),v in zip(R,p) if (v>-0.5 if W0==1200 else v>-1.6 and b[3]>=36)])
        for i,(b,v) in enumerate(P):
            g=[(b,v)]
            for q,u in P[i+1:]:
                a=g[-1][0];hh=max(a[3],q[3])
                if q[0]-a[0]-a[2]>gap*hh:break
                if abs(q[1]+q[3]/2-a[1]-a[3]/2)<.5*hh and .5<q[3]/a[3]<2 and q[0]>=a[0]+a[2]*.5:g.append((q,u))
            if len(g)<2 or (W0!=1200 and max(u for _,u in g)<2.5): continue
            sc=sum(min(u,3)+.5 for _,u in g[:12])
            if sc>best[0]:
                x0=min(z[0][0] for z in g);y0=min(z[0][1] for z in g);x1=max(z[0][0]+z[0][2] for z in g);y1=max(z[0][1]+z[0][3] for z in g)
                best=(round(float(sc),2),len(g),f'{x0/W:.3f},{y0/H:.3f},{x1/W:.3f},{y1/H:.3f}')
    return best
def page(f):
    global M
    if M is None: M=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'clf.pkl'),'rb'))
    im=load(f)
    if im is None:return None
    A=page1(im,1200)
    B=page1(cv2.resize(im,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA),500,4)
    if os.environ.get('ROT'):
        for k in(cv2.ROTATE_90_CLOCKWISE,cv2.ROTATE_90_COUNTERCLOCKWISE):
            C=page1(cv2.rotate(im,k),1200)
            if C[0]>=3.5 and C[1]>=3 and C[0]>max(A,B)[0]:A=(C[0],C[1],'rot '+C[2])
    return max(A,B)
def run(F,out,show=25):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(7) as e:R=list(e.map(page,F,chunksize=4))
    L=sorted([(*r,f) for r,f in zip(R,F) if r],reverse=True)
    open(out,'a',encoding='utf8').writelines('\t'.join(map(str,q))+'\n' for q in L)
    for q in L[:show]:print(*q)
if __name__=='__main__':
    if sys.argv[1]=='train':
        from sklearn.svm import SVC,LinearSVC
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        random.seed(1);X=[feat(tree()) for _ in range(12000)];n=len(X)
        F=[]
        bad={('p93',i) for i in list(range(0,70))}|{('mcg',277)}
        for d in sys.argv[2:]:
            for f in glob.glob(d+'/*.jpg'):
                try:k=int(os.path.basename(f)[:4])
                except:continue
                if (os.path.basename(d),k) not in bad:F.append(f)
        random.shuffle(F);N=[]
        for f in F[:130]:
            for R in comps(load(f)):
                for _,m in random.sample(R,min(len(R),220)):N.append(feat(m))
        print(n,len(N));Y=[1]*n+[0]*len(N)
        from sklearn.ensemble import HistGradientBoostingClassifier
        M=HistGradientBoostingClassifier(max_iter=300,learning_rate=.1).fit(np.array(X+N),Y)
        pickle.dump(M,open('clf.pkl','wb'));print('ok')
    else:
        F=[]
        for a in sys.argv[2:]:F+=sorted(glob.glob(a+'/*.jpg')) if os.path.isdir(a) else [a]
        run(F,sys.argv[1])
