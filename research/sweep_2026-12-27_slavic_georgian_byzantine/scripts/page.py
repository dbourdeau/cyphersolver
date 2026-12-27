"""page.py VOL page... : single page JPGs from the archive.org item old_rus"""
import sys,urllib.request,urllib.parse,time
v=sys.argv[1]; name={'I':'I_Heorhiia_Velykomuch','II':'\u0406\u0406','III':'\u0406\u0406\u0406','IV':'\u0406V','V':'V','VI':'V\u0406','VII1':'V\u0406\u0406_\u0406','VII2':'V\u0406\u0406_\u0406\u0406','VIII':'V\u0406\u0406\u0406','IX':'\u0406\u0425','X1':'X_\u0406','X2':'X_\u0406\u0406','SB':'I_Spasa_na_Berestovi'}[v]
for p in sys.argv[2:]:
    q=urllib.parse.quote(f'{name}_jp2.zip/{name}_jp2/{name}_{int(p):04d}.jp2')
    u=f'https://archive.org/download/old_rus/{q}?ext=jpg'
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'manuscript-research-script/1.0'}),timeout=100).read()
        open(f'{v}_{p}.jpg','wb').write(r); print(p,len(r),r[:4])
    except Exception as e: print(p,e)
    time.sleep(2)
