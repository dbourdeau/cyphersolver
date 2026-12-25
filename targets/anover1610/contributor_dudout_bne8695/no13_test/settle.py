"""python3 settle.py : the signs of the blind copies of V1-V3 settled afterwards on the image, with the clear leaf known (not blind); writes copies/V?_settled.txt."""
import re
V1=[('p1.04','fal C 53','fal l 53'),('p1.08',' 104 ',' 101s '),('p1.10','35 26 P 57','35 26 D 57'),('p1.11',' 104 ',' 101s '),('p1.12','26 cim pan','26 zim pan'),('p1.14','28 cin clo','28 n clo'),('p1.19','26 cin fal','26 zim fal'),('p1.27','37 ya x','37 ye x'),('p2.01','37 hol 33','37 hols 33'),('p2.01',' cimg ',' zims '),('p2.02',' pag ',' pas '),('p2.05','26 cim bis','26 zim bis'),('p2.30',' 104 ',' 101s '),('p2.30',' 115 ',' 115s '),('p3.20',' 104 ',' 101s '),('p3.22',' 104 ',' 101s '),('p3.22','26 cim','26 zim')]
V3=[('p1.12','55 cin 54','55 zin 54'),('p2.08',' hol ',' hols '),('p2.10',' hol ',' hols '),('p2.11',' cim ',' zim ')]
for n,src,fx in(('V1','V1_cipher.txt',V1),('V2','V2_cipher.txt',[]),('V3','V3_cipher.txt',V3)):
    out=[]
    for l in open('copies/'+src,encoding='utf8').read().split('\n'):
        for a,x,y in fx:
            if l.startswith(n+a+' '):
                assert x in l,(n,a,x,l); l=l.replace(x,y)
        if l[:1]=='V': l=re.sub(r'(?<= )Je(?= |$)','je',l); l=re.sub(r'(?<= )P(?= |$)','p',l)
        out.append(l)
    out.insert(1,'# Settled afterwards on the image, clear leaf known (not blind): '+(', '.join(f'{a}{x if x[0]==" " else " "+x} ->{y if y[0]==" " else " "+y}' for a,x,y in fx) or 'nothing')+'. Je is written je and P is written p, as in key.tsv.')
    open(f'copies/{n}_settled.txt','w',encoding='utf8').write('\n'.join(out))
