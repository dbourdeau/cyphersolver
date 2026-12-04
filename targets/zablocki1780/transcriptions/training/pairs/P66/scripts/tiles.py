import sys,re
from PIL import Image, ImageOps, ImageDraw
PAGES={'5R':('c14_5.jpg',2085,3335,[681+round(i*86.6) for i in range(20)]),
 '6L':('c14_6.jpg',495,1765,[562,650,734,822,911,1003,1085,1170,1257,1348,1440,1529,1618,1713,1803,1902,2001,2095,2194,2278,2378,2465]),
 '6R':('c14_6.jpg',1875,3315,[544,622,708,792,871,954,1040,1129,1215,1296,1383,1467,1550,1637,1725,1815,1901,1992,2079,2170,2257,2339,2425,2500]),
 '7L':('c14_7.jpg',485,1775,[526,600,677,754,823,895,965,1039,1113,1185,1258,1332,1399,1470,1542,1616,1694,1773,1854,1935,2017,2098,2183])}
D='<workdir>/zablocki_pairs/P66/img/'
def main(raw,out,targets,pages=PAGES,d=D,cols=3,rows=6,tw=250,th=96,sc=2):
    lines={}
    for l in open(raw):
        t=l.split(); lines[t[0]]=t[1:]
    ims={}
    sheet=Image.new('L',(cols*tw*sc,rows*(th*sc+22)),255); dr=ImageDraw.Draw(sheet)
    for n,t in enumerate(targets[:cols*rows]):
        lab,pos=t.split(':'); pos=int(pos); pg=lab[:2]; li=int(lab[2:])-1
        f,x0,x1,ys=pages[pg]
        if f not in ims: ims[f]=Image.open(d+f).convert('L')
        g=lines[lab]; w=[len(re.sub(r'\D','',x))+1.3 for x in g]; tot=sum(w)
        cx=x0+(sum(w[:pos-1])+w[pos-1]/2)/tot*(x1-x0); y=ys[li]
        c=ims[f].crop((int(cx-tw/2),int(y-th/2-4),int(cx+tw/2),int(y+th/2-4)))
        c=ImageOps.autocontrast(c,cutoff=1).resize((tw*sc,th*sc),Image.BICUBIC)
        X=(n%cols)*tw*sc; Y=(n//cols)*(th*sc+22)
        sheet.paste(c,(X,Y+22)); dr.text((X+4,Y+4),'%s:%d  %s'%(lab,pos,g[pos-1]),fill=0)
        dr.line((X,Y+22,X,Y+22+th*sc),fill=0)
    sheet.save(out,quality=88); print(out,sheet.size)
if __name__=='__main__':
    main(sys.argv[1],sys.argv[2],sys.argv[3:])
