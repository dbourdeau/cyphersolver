# AHN charters on Monasterium.net: both sides (3 images at most for the two Rocas quires), one request every 3 s
import urllib.request,urllib.error,time,sys
S=sys.argv[1];B='http://images.monasterium.net/img/ES-AHN/'
L='''1564_13 Santa_Maria_Ribeira/31289579.jpg|1509_1 Monasterio_Santa_Maria_de_Oseira//31287359.jpg|1508_2 Monasterio_Santa_Maria_de_Oseira//31287321.jpg|1508_3 Monasterio_Santa_Maria_de_Oseira//31287323.jpg|1508_4 Monasterio_Santa_Maria_de_Oseira//31287325.jpg|1508_8 Monasterio_Santa_Maria_de_Oseira//31287333.jpg|1508_9 Monasterio_Santa_Maria_de_Oseira//31287335.jpg|1508_10 Monasterio_Santa_Maria_de_Oseira//31287337.jpg|1508_11 Monasterio_Santa_Maria_de_Oseira//31287339.jpg|1508_15 Monasterio_Santa_Maria_de_Oseira//31287347.jpg|1508_14 Monasterio_Santa_Maria_de_Oseira//31287345.jpg|1508_5 DOZON//31287327.jpg|1508_6 DOZON//31287329.jpg|1508_7 DOZON//31287331.jpg|1508_1 DOZON//31287319.jpg|1508_13 DOZON//31287343.jpg|1508_12 DOZON//31287341.jpg|1784_1 CARBOEIRO//32909781.JPG|1784_2 CARBOEIRO//32909783.JPG|1565_6 San_Pedro_Rocas//31289605.jpg|1565_8 San_Pedro_Rocas//31289619.jpg|1565_7 San_Pedro_Rocas//31289607.jpg|1437_1 Santa_Maria_Melon/31284433.jpg|1437_2 Santa_Maria_Melon/31284435.jpg|1437_3 Santa_Maria_Melon/31284437.jpg|1561_2 Santo_Estevo/31289449.jpg|1561_1 Santo_Estevo/31289447.jpg|1561_4 Santo_Estevo/31289453.jpg|1430_16 CELANOVA//31284075.jpg|1430_17 CELANOVA//31284077.jpg|1786_12 LEREZ//32909879.JPG'''
import re
for x in L.split('|'):
    k,p=x.split();
    m=re.search(r'(\d+)(\.\w+)$',p)
    for n in (1,2):
        u=B+p[:m.start()]+str(int(m[1])+n-1)+m[2]
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read();open(f'{S}/mo/{k}_{n}.jpg','wb').write(b);print(k,n,len(b),flush=True)
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,u,flush=True)
            if e.code in(403,429): sys.exit()
        except Exception as e: print('ERR',u,e,flush=True)
        time.sleep(3)
print('DONE')
