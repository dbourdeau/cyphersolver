import numpy as np,json
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
im0=Image.open('plate.png').convert('L');a=np.array(im0).astype(float)
bg=nd.gaussian_filter(nd.grey_dilation(a,size=(25,25)),10);r=a/bg
b=(r<.80);b[:, :172]=0;b[:, 672:]=0
# frame lines: long horizontal/vertical runs
fr=np.zeros_like(b)
lab,n=nd.label(b,np.ones((3,3)));ob=nd.find_objects(lab)
C=[];M={}
for i,o in enumerate(ob):
    h=o[0].stop-o[0].start;w=o[1].stop-o[1].start;m=lab[o]==i+1;ar=int(m.sum())
    if ar<8: continue
    if (w>90 and ar<w*4.2) or h>70 or (w>28 and h<7) or (h>38 and w<8): continue
    C.append([o[1].start,o[0].start,o[1].stop,o[0].stop,ar,i+1])
L=json.load(open('lines0.json'));xm=657.;lines=[]
for y0,y1,s,pk in L:
    for p in pk:
        if y0-5<=p<y1+5 and not any(abs(p-q)<16 for q,_ in lines): lines.append((p,s))
lines.sort();rows=[[] for _ in lines]
for c in C:
    x=(c[0]+c[2])/2;y=(c[1]+c[3])/2;d=[abs(y-(p+s*(x-xm))) for p,s in lines];i=int(np.argmin(d))
    if d[i]<26 and not (2020<y<2425): rows[i].append(c)
S=[]
for i,r_ in enumerate(rows):
    big=sorted(c for c in r_ if c[4]>=45 or max(c[2]-c[0],c[3]-c[1])>=13);small=[c for c in r_ if c not in big]
    g=[]
    for c in big:
        if g and c[0]-g[-1]['b'][2]<=-2 and min(c[2],g[-1]['b'][2])-c[0]>0.35*min(c[2]-c[0],g[-1]['b'][2]-g[-1]['b'][0]):
            q=g[-1];q['b']=[q['b'][0],min(q['b'][1],c[1]),max(q['b'][2],c[2]),max(q['b'][3],c[3])];q['l'].append(c[5])
        else: g.append({'b':c[:4],'l':[c[5]]})
    for c in small:
        if not g: continue
        def ds(q):
            q=q['b'];dx=max(q[0]-c[2],c[0]-q[2],0);dy=max(q[1]-c[3],c[1]-q[3],0);return dx+dy*.7
        k=min(range(len(g)),key=lambda k:ds(g[k]))
        if ds(g[k])<=14: q=g[k];q['l'].append(c[5]);t=q['b'];q['b']=[min(t[0],c[0]),min(t[1],c[1]),max(t[2],c[2]),max(t[3],c[3])]
    S.append(g)
print(len(lines),sum(map(len,S)),[len(g) for g in S])
json.dump(S,open('signs3.json','w'));np.save('lab.npy',lab)
im=im0.convert('RGB');K=3;F=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
n=len(lines)
for j in range(0,n,8):
    a_,b_=j,min(j+8,n);ys=[lines[a_][0]-30,lines[b_-1][0]+32];c=im.crop((165,ys[0],690,ys[1])).resize((525*K,(ys[1]-ys[0])*K),3);d=ImageDraw.Draw(c)
    for i in range(a_,b_):
        for k,q in enumerate(S[i]):
            q=q['b'];d.rectangle(((q[0]-165)*K,(q[1]-ys[0])*K,(q[2]-165)*K,(q[3]-ys[0])*K),outline='red' if k%2 else 'blue',width=2);d.text(((q[0]-165)*K+2,(q[1]-ys[0])*K-19),f'{i+1}.{k+1}',font=F,fill='green')
    c.save(f'sh{j//8+1}.png')
