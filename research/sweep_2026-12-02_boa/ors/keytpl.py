import numpy as np, pickle
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
im=Image.open('K.png').convert('L'); A=np.array(im)<128
letters="ا ب ت ث ج ح خ د ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن و ه ی".split()
def row(y0,y1,exp):
    band=A[y0:y1]; cols=ndi.binary_dilation(band.sum(0)>0,iterations=9)
    lab,n=ndi.label(cols); out=[]
    for k in range(1,n+1):
        xs=np.where(lab==k)[0]; sub=band[:,xs.min():xs.max()+1]
        if sub.sum()<150: continue
        ys,xx=np.where(sub); out.append((xs.max(),sub[ys.min():ys.max()+1,xx.min():xx.max()+1]))
    out=sorted(out,key=lambda t:-t[0]); print(len(out),exp); return out
top=row(0,135,14); bot=row(315,450,13)
tpl={L_:s for L_,(x,s) in zip(letters,top+bot)}
pickle.dump(tpl,open('keytpl.pkl','wb'))
W=100; sheet=Image.new('L',(W*9,W*3),255); d=ImageDraw.Draw(sheet)
for i,(k,v) in enumerate(tpl.items()):
    t=Image.fromarray((~v).astype('uint8')*255); t.thumbnail((W-14,W-24)); sheet.paste(t,((i%9)*W+7,(i//9)*W+14)); d.text(((i%9)*W+3,(i//9)*W),str(i),fill=0)
sheet.save('keytpl_sheet.png')
