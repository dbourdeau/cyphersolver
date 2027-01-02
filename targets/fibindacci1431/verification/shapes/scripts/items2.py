import runpy,random,json
m=runpy.run_path('scripts/items.py'); I=m['I']; I.clear(); s=m['s'];p=m['p']
s('D2','P1L41:285 P1L41:445 P1L41:1165 P1L36:935 P1L36:985 P1L24:232 P1L24:990 P1L34:1838 P1L34:1950 P2L18:640 P2L18:1165 P2L24:1775 P2L24:1950 P1L35:3005 P1L34:725 P2L04:115')
p('D2','f1',1900,0,.9,'R7L1:1077:275 R7L1:1145:275 R7L1:1198:275 R7L1:690:278'); p('D2','f1',0,0,.9,'R7L2:945:390 R7L2:1018:395 R7L2:740:395 R7L1:300:280'); p('D2','f2',0,0,.5,'R7V1:1655:115 R7V1:1625:112 R7V1:1295:100 R7V1:1358:102 R7V1:1385:102')
F=m['F'];F['f2']='R3767/img23028.jpg'
m['sheets'](list(range(len(I))),'work/self2_',48,8,lambda i:I[i][1]+':'+str(I[i][3]))
for w,seed in (('X',303),('Y',404)):
    o=list(range(len(I)));random.Random(seed).shuffle(o);m['sheets'](o,f'blind/{w}2_sheet');json.dump([list(I[i]) for i in o],open(f'work/order2_{w}.json','w'))
print(len(I))
